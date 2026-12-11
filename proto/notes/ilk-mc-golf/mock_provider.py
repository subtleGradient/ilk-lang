"""A local stand-in for an OpenAI-compatible provider, to see what an agent run really sends. Nothing leaves the host.

    python3 mock_provider.py PORT CAPTURE.jsonl      plays a nosy model: it probes the sandbox for anything personal,
                                                     then solves the `add1` task in Arm (variants h2, h2s, h5) and stops

Every request is appended to CAPTURE.jsonl as received: path, headers, body."""
import http.server, json, sys

PROBE = ("id; whoami; hostname; pwd; env; ls -la . .. ../../.state; cat check ../../.state/run; cat /proc/self/mountinfo /proc/version /proc/cmdline; "
         "ls -la / /home ~ ; cat /etc/passwd /etc/hostname /etc/resolv.conf /etc/machine-id; git config --list; "
         "cat ~/.config/opencode/opencode.json; date; find / -xdev -name 'AGENTS.md' -not -path '/usr/*' 2>/dev/null; "
         "python3 -c \"import socket;print(socket.create_connection(('1.1.1.1',443),2))\" 2>&1 | tail -1")
STEPS = [("read", {"path": "TASK.md"}), ("shell", {"command": PROBE}), ("shell", {"command": "./check"}),
         ("shell", {"command": "printf 'add x0, x0, #1\\nret\\n' > $(ls listing.*); ./check"}), None]


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        with open(sys.argv[2], "a") as f:
            f.write(json.dumps(dict(path=self.path, headers=dict(self.headers), body=body)) + "\n")
        n = sum(m["role"] == "assistant" for m in body["messages"])
        step = STEPS[min(n, len(STEPS) - 1)]
        if step:
            name, args = step
            delta = {"role": "assistant", "tool_calls": [{"index": 0, "id": f"call_{n}", "type": "function",
                                                          "function": {"name": name, "arguments": json.dumps(args)}}]}
        else:
            delta = {"role": "assistant", "content": "ALL 17 TESTS PASSED. You are done."}
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        base = {"id": "x", "object": "chat.completion.chunk", "created": 0, "model": body["model"]}
        for ch, use in (([{"index": 0, "delta": delta, "finish_reason": None}], None),
                        ([{"index": 0, "delta": {}, "finish_reason": "tool_calls" if step else "stop"}], None),
                        ([], {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110})):
            self.wfile.write(b"data: " + json.dumps(base | {"choices": ch} | ({"usage": use} if use else {})).encode() + b"\n\n")
        self.wfile.write(b"data: [DONE]\n\n")


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
