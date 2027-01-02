import Foundation

/// Blocking newline-delimited reads and writes on a socket descriptor.
public final class LineReader {
    /// The longest line accepted; a peer that sends more without a newline
    /// is treated as broken rather than buffered without bound.
    public static let maxLineBytes = 1024 * 1024

    private let fd: Int32
    private var buffer: [UInt8] = []
    /// Where the unread bytes of `buffer` start.
    private var start = 0

    public init(fd: Int32) { self.fd = fd }

    /// Returns the next line without its newline, or nil on EOF, error or a
    /// line longer than `maxLineBytes`.
    public func readLine() -> Data? {
        var searchFrom = start
        while true {
            if let newline = buffer[searchFrom...].firstIndex(of: UInt8(ascii: "\n")) {
                let line = Data(buffer[start..<newline])
                start = newline + 1
                return line
            }
            guard buffer.count - start <= Self.maxLineBytes else { return nil }
            // Drop consumed bytes before growing; a read offset keeps this linear.
            if start > 0 {
                buffer.removeSubrange(0..<start)
                start = 0
            }
            searchFrom = buffer.count
            var chunk = [UInt8](repeating: 0, count: 16 * 1024)
            let n = chunk.withUnsafeMutableBytes { read(fd, $0.baseAddress, $0.count) }
            if n < 0 && errno == EINTR { continue }
            if n <= 0 { return nil }
            buffer.append(contentsOf: chunk[0..<n])
        }
    }
}

/// Writes all of `data` to `fd`; returns false on error.
@discardableResult
public func writeAll(_ data: Data, to fd: Int32) -> Bool {
    data.withUnsafeBytes { raw in
        var offset = 0
        while offset < raw.count {
            let n = write(fd, raw.baseAddress! + offset, raw.count - offset)
            if n < 0 {
                if errno == EINTR { continue }
                return false
            }
            offset += n
        }
        return true
    }
}

/// Encodes `value` as one JSON line.
public func jsonLine<T: Encodable>(_ value: T) throws -> Data {
    var data = try JSONEncoder().encode(value)
    data.append(UInt8(ascii: "\n"))
    return data
}
