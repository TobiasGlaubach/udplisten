import argparse
import socket

DEFAULT_PORT = 1239
BUFFER_SIZE = 1024


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="udplisten",
        description="UDP broadcast discovery listener",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"UDP port to listen on (default: {DEFAULT_PORT})",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.bind(("", args.port))

    print(f"Listening for UDP broadcasts on port {args.port}...", flush=True)

    try:
        while True:
            data, addr = sock.recvfrom(BUFFER_SIZE)
            print(f"Received:\n{data}\nfrom {addr}\n==============", flush=True)
    except KeyboardInterrupt:
        print("\nShutting down.")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
