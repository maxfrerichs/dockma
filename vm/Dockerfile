# syntax=docker/dockerfile:1
# Builds the dockma guest: an uncompressed arm64 kernel Image (dockma-kernel)
# and an lz4 initramfs (dockma-initrd.img), named as LinuxKit names its
# kernel+initrd output. Build with `make guest`; outputs land in vm/out/.

ARG ALPINE=alpine:3.25
ARG GOLANG=golang:1.27-alpine3.25

# --- Kernel ----------------------------------------------------------------
FROM ${ALPINE} AS kernel-src
ARG KERNEL_VERSION=7.3.11
ARG KERNEL_SHA256=8113b22d40f3b971283e134e5c666b3ad7f3874d9c1e9bbc0356ca3ff6cfc65e
ARG MOBY_VERSION=29.10.2
# contrib/check-config.sh at the docker-v${MOBY_VERSION} tag; it runs in this
# stage before the kernel is built, so it is pinned like the sources.
ARG CHECK_CONFIG_SHA256=07dd6666c6f1edb3c8f6e534aeb0926683967e4dca358c4e7df53582713f7f4d
RUN apk add --no-cache build-base linux-headers bison flex bc perl openssl-dev elfutils-dev xz bash zstd
WORKDIR /build
RUN wget -q https://cdn.kernel.org/pub/linux/kernel/v${KERNEL_VERSION%%.*}.x/linux-${KERNEL_VERSION}.tar.xz \
 && echo "${KERNEL_SHA256}  linux-${KERNEL_VERSION}.tar.xz" | sha256sum -c - \
 && tar xf linux-${KERNEL_VERSION}.tar.xz && rm linux-${KERNEL_VERSION}.tar.xz \
 && mv linux-${KERNEL_VERSION} linux \
 && wget -q -O /build/check-config.sh https://raw.githubusercontent.com/moby/moby/docker-v${MOBY_VERSION}/contrib/check-config.sh \
 && echo "${CHECK_CONFIG_SHA256}  /build/check-config.sh" | sha256sum -c -

# The kernel's own cpio generator creates device nodes without mknod, which
# BuildKit does not permit.
FROM kernel-src AS cpiotool
RUN gcc -O2 -o /usr/local/bin/gen_init_cpio /build/linux/usr/gen_init_cpio.c

FROM kernel-src AS kernel
WORKDIR /build/linux
# Host file changes into guest inotify; built into virtiofs, which the agent feeds.
COPY kernel/dockma_notify.c fs/fuse/
RUN echo "virtiofs-y += dockma_notify.o" >>fs/fuse/Makefile
# The Mac reports whoever asks as the owner, so a getattr by root leaves 0:0 on
# the inode, and the guest's own owner check then refuses chmod and utime from
# the user who wrote the file. Without default_permissions the Mac decides.
RUN sed -i 's/ctx->default_permissions = 1;/ctx->default_permissions = 0;/' fs/fuse/virtio_fs.c \
 && grep -q 'ctx->default_permissions = 0;' fs/fuse/virtio_fs.c
COPY kernel/dockma.config kernel/debug.config /build/
# DEBUG=1 (make guest DEBUG=1) builds the debug guest: docs/debugging.md.
ARG DEBUG=0
RUN cp /build/dockma.config /build/fragments.config \
 && if [ "$DEBUG" = 1 ]; then cat /build/debug.config >>/build/fragments.config; fi \
 && make ARCH=arm64 tinyconfig \
 && scripts/kconfig/merge_config.sh -m .config /build/fragments.config \
 && make ARCH=arm64 olddefconfig
# Every fragment option must survive olddefconfig; a dropped one means an
# unmet dependency that would otherwise fail silently at runtime. Every
# disabled one must stay disabled; another option's select can re-enable it.
RUN missing=0; \
    while IFS= read -r line; do \
      case "$line" in \
      CONFIG_*=*) grep -qx "$line" .config || { echo "fragment option not applied: $line"; missing=1; } ;; \
      "# CONFIG_"*" is not set") opt=${line#"# "}; opt=${opt%% *}; \
        if grep -q "^$opt=" .config; then echo "fragment option not disabled: $opt"; missing=1; fi ;; \
      esac; \
    done < /build/fragments.config; \
    exit $missing
COPY kernel/check-docker-config.sh /build/
RUN sh /build/check-docker-config.sh /build/check-config.sh .config
# /proc/version names dockma as the builder, not the BuildKit sandbox.
RUN make ARCH=arm64 KBUILD_BUILD_USER=dockma KBUILD_BUILD_HOST=dockma.dev -j"$(nproc)" Image \
 && mkdir -p /out && cp arch/arm64/boot/Image /out/dockma-kernel && cp .config /out/kernel.config

# --- Guest agent -----------------------------------------------------------
FROM ${GOLANG} AS agent
WORKDIR /src
COPY agent/go.mod agent/go.sum ./
RUN go mod download
COPY agent/ ./
ARG DEBUG=0
# Go checks the module against sum.golang.org, as it does the agent's dependencies.
ARG DELVE_VERSION=v1.28.0
# The debug guest's agent keeps its symbols and skips optimizations for Delve.
RUN go vet ./... && go test ./... \
 && mkdir -p /out/debug \
 && if [ "$DEBUG" = 1 ]; then \
      CGO_ENABLED=0 go build -trimpath -gcflags='all=-N -l' -o /out/dockma-agent . \
      && CGO_ENABLED=0 GOBIN=/out/debug go install github.com/go-delve/delve/cmd/dlv@${DELVE_VERSION}; \
    else \
      CGO_ENABLED=0 go build -trimpath -ldflags='-s -w' -o /out/dockma-agent .; \
    fi

# --- Docker static bundle --------------------------------------------------
FROM ${ALPINE} AS docker
ARG DOCKER_VERSION=29.10.2
ARG DOCKER_SHA256=99b00c61e432feedd1c723fb95c9d8b639e7d46948d527346764f467611d205f
WORKDIR /build
RUN wget -q https://download.docker.com/linux/static/stable/aarch64/docker-${DOCKER_VERSION}.tgz \
 && echo "${DOCKER_SHA256}  docker-${DOCKER_VERSION}.tgz" | sha256sum -c - \
 && tar xzf docker-${DOCKER_VERSION}.tgz \
 && mkdir -p /out \
 && cd docker && cp dockerd containerd containerd-shim-runc-v2 runc docker-proxy docker-init /out/

# --- Root filesystem and initramfs -----------------------------------------
FROM ${ALPINE} AS rootfs
RUN apk add --no-cache busybox-static nftables e2fsprogs e2fsprogs-extra ca-certificates-bundle tzdata cpio lz4
WORKDIR /rootfs
# copy_bin copies a dynamically linked musl binary plus the libraries ldd lists.
RUN mkdir -p bin sbin usr/bin usr/sbin lib usr/lib etc/ssl/certs proc sys dev run tmp root var/lib/docker mnt \
 && cp /bin/busybox.static bin/busybox && cp /bin/busybox.static busybox \
 && for applet in $(bin/busybox --list-full); do [ "$applet" = bin/busybox ] || ln -sf /bin/busybox "$applet"; done \
 && copy_bin() { rm -f "./$2"; cp "$1" "./$2"; ldd "$1" | awk '/=>/ {print $3; next} /ld-musl/ {print $1}' | sort -u \
      | while read -r lib; do mkdir -p ".$(dirname "$lib")"; cp -L "$lib" ".$lib"; done; } \
 && copy_bin /usr/sbin/nft usr/sbin/nft \
 && copy_bin /sbin/mke2fs sbin/mke2fs \
 && copy_bin /usr/sbin/resize2fs usr/sbin/resize2fs \
 && copy_bin /sbin/e2fsck sbin/e2fsck \
 && cp /etc/ssl/certs/ca-certificates.crt etc/ssl/certs/ \
 && mkdir -p usr/share && cp -a /usr/share/zoneinfo usr/share/
COPY --from=cpiotool /usr/local/bin/gen_init_cpio /usr/local/bin/
COPY --from=docker /out/ usr/bin/
COPY --from=agent /out/dockma-agent usr/bin/dockma-agent
COPY rootfs/ ./
COPY tests/ /tests/
# Delve and the agent wrapper; installed only into the debug guest.
COPY --from=agent /out/debug/ /debug/
COPY rootfs-debug/ /debug/
ARG DEBUG=0
RUN chmod 0755 init etc/init.d/* usr/libexec/dockma-disk usr/libexec/dockma-motd usr/share/udhcpc/default.script \
 && usr/sbin/nft --version && sbin/mke2fs -V && sbin/e2fsck -V \
 && sh /tests/dockma-disk-test.sh /rootfs/usr/libexec/dockma-disk /rootfs/bin/busybox \
 && sh /tests/dockma-motd-test.sh /rootfs/usr/libexec/dockma-motd /rootfs/bin/busybox \
 && if [ "$DEBUG" = 1 ]; then \
      cp /debug/dlv usr/bin/ && cp /debug/usr/libexec/dockma-agent-debug usr/libexec/ \
      && chmod 0755 usr/libexec/dockma-agent-debug \
      && sed -i 's|^::respawn:/usr/bin/dockma-agent$|::respawn:/usr/libexec/dockma-agent-debug|' etc/inittab \
      && grep -q dockma-agent-debug etc/inittab; \
    fi \
 && mkdir -p /out \
 && printf 'dir /dev 0755 0 0\nnod /dev/console 0600 0 0 c 5 1\nnod /dev/null 0666 0 0 c 1 3\n' > /tmp/devices \
 && { gen_init_cpio /tmp/devices; find . -mindepth 1 | sort | cpio -o -H newc --quiet; } \
    | lz4 -l -9 -q -c >/out/dockma-initrd.img \
 && du -sh /rootfs /out/dockma-initrd.img

FROM scratch
COPY --from=kernel /out/ /
COPY --from=rootfs /out/ /
# The host refuses a guest whose protocol number differs from its own.
COPY agent/protocol /guest-protocol
