package main

import (
	"context"
	"errors"
	"net"
	"net/http"
	"testing"
	"time"
)

func TestSubscribeCancelClosesChannel(t *testing.T) {
	w := newPortWatcher()
	updates, cancel := w.subscribe()
	if state := <-updates; len(state.Ports) != 0 || state.DockerReady {
		t.Fatalf("initial state = %+v", state)
	}
	cancel()
	cancel() // idempotent
	if _, open := <-updates; open {
		t.Fatal("channel still open after cancel")
	}
	w.update(func(s *watcherState) { s.Ports = []forwardedPort{{Port: 80, Target: "127.0.0.1:80"}} }) // must not panic
}

func TestSubscribeSeesReadinessChanges(t *testing.T) {
	w := newPortWatcher()
	updates, cancel := w.subscribe()
	defer cancel()
	<-updates
	w.setDockerReady(true)
	if state := <-updates; !state.DockerReady {
		t.Fatalf("after ready: %+v", state)
	}
	w.setDockerReady(true) // unchanged: no update
	select {
	case state := <-updates:
		t.Fatalf("unexpected update %+v", state)
	default:
	}
	w.setDockerReady(false)
	if state := <-updates; state.DockerReady {
		t.Fatalf("after not ready: %+v", state)
	}
}

func TestRelistGivesUpOnASilentDockerd(t *testing.T) {
	l, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	defer l.Close()
	// Accepts connections and never answers, like a wedged dockerd.
	go func() {
		for {
			c, err := l.Accept()
			if err != nil {
				return
			}
			defer c.Close()
		}
	}()
	old := relistTimeout
	relistTimeout = 100 * time.Millisecond
	defer func() { relistTimeout = old }()
	w := newPortWatcher()
	w.client = &http.Client{Transport: &http.Transport{
		DialContext: func(ctx context.Context, _, _ string) (net.Conn, error) {
			var d net.Dialer
			return d.DialContext(ctx, "tcp", l.Addr().String())
		},
	}}
	done := make(chan error, 1)
	go func() { done <- w.relist(context.Background()) }()
	select {
	case err := <-done:
		if !errors.Is(err, context.DeadlineExceeded) {
			t.Fatalf("relist = %v, want a deadline error", err)
		}
	case <-time.After(5 * time.Second):
		t.Fatal("relist still waiting after 5 s")
	}
}
