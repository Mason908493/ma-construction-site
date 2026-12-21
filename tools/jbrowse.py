#!/usr/bin/env python3
"""
Jarvis browser driver - talks to a Chrome running with --remote-debugging-port.
Pure stdlib: no pip installs, no Node. Runs ON the Mac.

  python3 jbrowse.py tabs | open URL | goto URL | title | url | text | html
  python3 jbrowse.py eval "EXPR"
  python3 jbrowse.py click "CSS"      | clicktext "Visible Text"
  python3 jbrowse.py fill "CSS" "val"
  python3 jbrowse.py shot ~/Desktop/shot.png
"""
import base64, json, os, socket, struct, sys, time, urllib.parse, urllib.request

PORT = int(os.environ.get("CDP_PORT", "9222"))
BASE = "http://127.0.0.1:%d" % PORT


class WS:
    def __init__(self, url):
        u = urllib.parse.urlparse(url)
        self.s = socket.create_connection((u.hostname, u.port or 80), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        path = u.path + (("?" + u.query) if u.query else "")
        self.s.sendall(("GET %s HTTP/1.1\r\nHost: %s:%s\r\nUpgrade: websocket\r\n"
                        "Connection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
                        "Sec-WebSocket-Version: 13\r\n\r\n"
                        % (path, u.hostname, u.port, key)).encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            c = self.s.recv(4096)
            if not c:
                raise RuntimeError("handshake failed")
            buf += c
        if b"101" not in buf.split(b"\r\n")[0]:
            raise RuntimeError("WS refused: " + buf.split(b"\r\n")[0].decode())
        self.buf = buf.split(b"\r\n\r\n", 1)[1]
        self._id = 0

    def _recv(self, n):
        while len(self.buf) < n:
            c = self.s.recv(65536)
            if not c:
                raise RuntimeError("closed")
            self.buf += c
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def send(self, obj):
        data = json.dumps(obj).encode()
        h = bytearray([0x81]); n = len(data)
        if n < 126: h.append(0x80 | n)
        elif n < 65536: h.append(0x80 | 126); h += struct.pack(">H", n)
        else: h.append(0x80 | 127); h += struct.pack(">Q", n)
        m = os.urandom(4); h += m
        self.s.sendall(bytes(h) + bytes(b ^ m[i % 4] for i, b in enumerate(data)))

    def recv(self):
        b1, b2 = self._recv(2)
        op, ln = b1 & 0x0F, b2 & 0x7F
        if ln == 126: ln = struct.unpack(">H", self._recv(2))[0]
        elif ln == 127: ln = struct.unpack(">Q", self._recv(8))[0]
        p = self._recv(ln)
        if op == 0x8: raise RuntimeError("closed by browser")
        if op == 0x9: return self.recv()
        return p.decode("utf-8", "replace")

    def call(self, method, params=None, timeout=45):
        self._id += 1; mid = self._id
        self.send({"id": mid, "method": method, "params": params or {}})
        end = time.time() + timeout
        while time.time() < end:
            try: msg = json.loads(self.recv())
            except RuntimeError: return {}
            if msg.get("id") == mid: return msg
        return {"error": "timeout"}


def http(path):
    return json.loads(urllib.request.urlopen(BASE + path, timeout=20).read())


def pick_tab():
    tabs = http("/json/list")
    real = [t for t in tabs if t.get("type") == "page"
            and not t.get("url", "").startswith(("chrome://", "devtools://", "chrome-extension://"))]
    return (real or tabs)[0]


def connect():
    t = pick_tab()
    return WS(t["webSocketDebuggerUrl"]), t


def evaluate(expr):
    ws, _ = connect()
    r = ws.call("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
    res = r.get("result", {}).get("result", {})
    return res.get("value", res)


def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return
    c = a[0]
    if c == "tabs":
        for t in http("/json/list"):
            if t.get("type") == "page":
                print("  %-50s %s" % (t.get("title", "")[:50], t.get("url", "")[:70]))
    elif c == "open":
        url = a[1] if len(a) > 1 else "about:blank"
        r = urllib.request.Request(BASE + "/json/new?" + urllib.parse.quote(url, safe=":/?=&"), method="PUT")
        print("opened:", json.loads(urllib.request.urlopen(r, timeout=20).read()).get("id"))
    elif c == "url": print(evaluate("location.href"))
    elif c == "title": print(evaluate("document.title"))
    elif c == "text": print(evaluate("document.body ? document.body.innerText.slice(0,4000) : '(no body)'"))
    elif c == "html": print(evaluate("document.documentElement.outerHTML.slice(0,20000)"))
    elif c == "eval": print(evaluate(a[1]))
    elif c == "goto":
        ws, _ = connect(); ws.call("Page.enable"); ws.call("Page.navigate", {"url": a[1]}); time.sleep(3)
        print(evaluate("document.title"), "|", evaluate("location.href"))
    elif c == "click":
        s = json.dumps(a[1])
        print(evaluate("(()=>{const e=document.querySelector(%s);if(!e)return 'NOT FOUND: '+%s;"
                       "e.scrollIntoView({block:'center'});e.click();"
                       "return 'clicked '+(e.innerText||e.tagName).slice(0,60)})()" % (s, s)))
    elif c == "clicktext":
        w = json.dumps(a[1]); wl = json.dumps(a[1].lower())
        print(evaluate("(()=>{const w=%s;const els=[...document.querySelectorAll('a,button,[role=button],"
                       "input[type=submit],div,span')];const e=els.find(x=>(x.innerText||'').trim()"
                       ".toLowerCase()===w)||els.find(x=>(x.innerText||'').trim().toLowerCase().includes(w));"
                       "if(!e)return 'NO TEXT: '+w;e.scrollIntoView({block:'center'});e.click();"
                       "return 'clicked: '+(e.innerText||'').trim().slice(0,60)})()" % wl))
    elif c == "fill":
        s, v = json.dumps(a[1]), json.dumps(a[2])
        print(evaluate("(()=>{const e=document.querySelector(%s);if(!e)return 'NOT FOUND: '+%s;e.focus();"
                       "const p=e.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;"
                       "Object.getOwnPropertyDescriptor(p,'value').set.call(e,%s);"
                       "e.dispatchEvent(new Event('input',{bubbles:true}));"
                       "e.dispatchEvent(new Event('change',{bubbles:true}));return 'filled'})()" % (s, s, v)))
    elif c == "shot":
        path = os.path.expanduser(a[1]) if len(a) > 1 else os.path.expanduser("~/Desktop/shot.png")
        ws, _ = connect(); ws.call("Page.enable")
        r = ws.call("Page.captureScreenshot", {"format": "png"})
        d = r.get("result", {}).get("data")
        if not d: print("shot failed:", json.dumps(r)[:200])
        else:
            open(path, "wb").write(base64.b64decode(d))
            print("saved:", path, os.path.getsize(path), "bytes")
    else: print("unknown:", c)


if __name__ == "__main__":
    main()
