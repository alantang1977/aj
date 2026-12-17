import base64
import gzip
import json
import os
import re
import ssl
import threading
import urllib.parse
import urllib.request

_SSL_CTX = ssl._create_unverified_context()

try:
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
except Exception:
    BaseHTTPRequestHandler = None
    ThreadingHTTPServer = None

try:
    import base.spider
except Exception:
    class _B:
        class spider:
            class Spider:
                pass
    base = _B()


_SITE = "https://9sex.com"
_M3U8_HOST = "https://ms3.bca834d60257.com"
_IMG_HOST = "https://img.jqotrwkiebik.com"
_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
                                                                 
_COVER_KEY = b"625222f9149e961d"
_COVER_IV = b"5efdtf6060e2o330"

                                         
_CATS = [
    ("new", "最新视频", "index"),
    ("recommend", "热门推荐", "index"),
    ("cat:9", "国产自拍原创", "cat"),
                               
    ("cat:28", "传媒出品", "cat"),
    ("cat:25", "日韩无码", "cat"),
    ("cat:21", "AI换脸", "cat"),
    ("cat:33", "私密探花", "cat"),
    ("cat:36", "禁忌乱伦", "cat"),
    ("cat:29", "欧美劲爆", "cat"),
    ("cat:22", "人性沦丧", "cat"),
    ("cat:6", "人妖男同", "cat"),
    ("cat:30", "黑料吃瓜热门", "cat"),
    ("cat:11", "劲爆身材", "cat"),
    ("cat:15", "激情撸管", "cat"),
    ("cat:14", "丝袜诱惑", "cat"),
    ("cat:8", "情色好莱坞", "cat"),
    ("cat:12", "娇花自慰", "cat"),
    ("cat:20", "动漫", "cat"),
    ("cat:13", "女神Cos", "cat"),
    ("cat:10", "极致黑炮", "cat"),
    ("cat:5", "百合女同", "cat"),
    ("cat:32", "人兽大战", "cat"),
    ("cat:31", "SM调教", "cat"),
    ("cat:34", "探秘阿拉伯世界", "cat"),
    ("cat:27", "猎奇", "cat"),
    ("cat:23", "孕妇", "cat"),
    ("cat:24", "情色综艺", "cat"),
    ("cat:17", "处女", "cat"),
    ("cat:35", "印巴咖喱味爱情动作", "cat"),
    ("cat:19", "男同", "cat"),
    ("ch:49", "糖心vlog", "ch"),
    ("ch:48", "兔子先生", "ch"),
    ("ch:47", "巨乳尤物", "ch"),
    ("ch:45", "Nico Love", "ch"),
    ("ch:43", "星空无限传媒", "ch"),
    ("ch:40", "天美传媒", "ch"),
    ("ch:38", "视频解说精选", "ch"),
    ("ch:37", "迷奸之家", "ch"),
    ("ch:36", "美足合辑", "ch"),
    ("ch:34", "蜜桃国产AV", "ch"),
    ("ch:32", "恐怖色情", "ch"),
    ("ch:31", "高清动漫", "ch"),
    ("ch:30", "AI明星变脸合集", "ch"),
    ("ch:29", "女同合集精选", "ch"),
    ("ch:28", "SWAG", "ch"),
    ("ch:27", "91探花", "ch"),
    ("ch:26", "JVID", "ch"),
    ("ch:25", "极品伪娘", "ch"),
    ("ch:24", "麻豆传媒", "ch"),
    ("ch:23", "网红·明星·门事件", "ch"),
    ("ch:22", "口爆之上帝视角", "ch"),
    ("ch:20", "狼友真实自录", "ch"),
    ("ch:18", "留学色批女孩", "ch"),
    ("ch:17", "网红柚子喵", "ch"),
    ("ch:13", "国产AV", "ch"),
    ("ch:3", "韩国三级片", "ch"),
]


                                                                               
_SBOX = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b,
    0xfe, 0xd7, 0xab, 0x76, 0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0,
    0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0, 0xb7, 0xfd, 0x93, 0x26,
    0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2,
    0xeb, 0x27, 0xb2, 0x75, 0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0,
    0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84, 0x53, 0xd1, 0x00, 0xed,
    0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f,
    0x50, 0x3c, 0x9f, 0xa8, 0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5,
    0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2, 0xcd, 0x0c, 0x13, 0xec,
    0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14,
    0xde, 0x5e, 0x0b, 0xdb, 0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c,
    0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79, 0xe7, 0xc8, 0x37, 0x6d,
    0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f,
    0x4b, 0xbd, 0x8b, 0x8a, 0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e,
    0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e, 0xe1, 0xf8, 0x98, 0x11,
    0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f,
    0xb0, 0x54, 0xbb, 0x16,
]
_INV_SBOX = [0] * 256
for _i, _v in enumerate(_SBOX):
    _INV_SBOX[_v] = _i
_RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1b, 0x36,
         0x6c, 0xd8, 0xab, 0x4d]


def _xtime(a):
    return ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else (a << 1) & 0xff


def _mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = _xtime(a)
        b >>= 1
    return r


def _mul_table(b):
    t = [0] * 256
    for a in range(256):
        t[a] = _mul(a, b)
    return t


_MUL2 = _mul_table(2)
_MUL3 = _mul_table(3)
_MUL9 = _mul_table(9)
_MUL11 = _mul_table(11)
_MUL13 = _mul_table(13)
_MUL14 = _mul_table(14)


                                                               
                                         
                                                      
                    
_TD0 = []
_TD1 = []
_TD2 = []
_TD3 = []
for _x in range(256):
    _s = _INV_SBOX[_x]
    _TD0.append((_MUL14[_s] << 24) | (_MUL9[_s] << 16) | (_MUL13[_s] << 8) | _MUL11[_s])
    _TD1.append((_MUL11[_s] << 24) | (_MUL14[_s] << 16) | (_MUL9[_s] << 8) | _MUL13[_s])
    _TD2.append((_MUL13[_s] << 24) | (_MUL11[_s] << 16) | (_MUL14[_s] << 8) | _MUL9[_s])
    _TD3.append((_MUL9[_s] << 24) | (_MUL13[_s] << 16) | (_MUL11[_s] << 8) | _MUL14[_s])


def _inv_mix_word(w):
    a0 = (w >> 24) & 0xff
    a1 = (w >> 16) & 0xff
    a2 = (w >> 8) & 0xff
    a3 = w & 0xff
    return ((_MUL14[a0] ^ _MUL11[a1] ^ _MUL13[a2] ^ _MUL9[a3]) << 24) |\
           ((_MUL9[a0] ^ _MUL14[a1] ^ _MUL11[a2] ^ _MUL13[a3]) << 16) |\
           ((_MUL13[a0] ^ _MUL9[a1] ^ _MUL14[a2] ^ _MUL11[a3]) << 8) |\
           (_MUL11[a0] ^ _MUL13[a1] ^ _MUL9[a2] ^ _MUL14[a3])


_RK_CACHE = {}


def _dec_round_keys(key):
    hit = _RK_CACHE.get(key)
    if hit is not None:
        return hit
    aes = _PureAES(key)
    rk = []
    for w in aes.w:
        rk.append((w[0] << 24) | (w[1] << 16) | (w[2] << 8) | w[3])
    dw = list(rk)
    for rnd in range(1, aes.nr):
        for j in range(4):
            dw[4 * rnd + j] = _inv_mix_word(rk[4 * rnd + j])
    res = (dw, aes.nr)
    if len(_RK_CACHE) > 4:
        _RK_CACHE.clear()
    _RK_CACHE[key] = res
    return res


class _PureAES(object):
    def __init__(self, key):
        self.nk = len(key) // 4
        self.nr = self.nk + 6
        w = [list(key[i * 4:(i + 1) * 4]) for i in range(self.nk)]
        for i in range(self.nk, 4 * (self.nr + 1)):
            t = list(w[i - 1])
            if i % self.nk == 0:
                t = t[1:] + t[:1]
                t = [_SBOX[x] for x in t]
                t[0] ^= _RCON[i // self.nk - 1]
            elif self.nk > 6 and i % self.nk == 4:
                t = [_SBOX[x] for x in t]
            w.append([w[i - self.nk][j] ^ t[j] for j in range(4)])
        self.w = w


def _pkcs7_unpad(raw):
    if not raw:
        return b""
    n = raw[-1]
    if 1 <= n <= 16 and n <= len(raw) and raw[-n:] == bytes([n]) * n:
        return bytes(raw[:-n])
    return bytes(raw)


def _dec_block_t(blk, rk, nr):
    s0 = (blk[0] << 24) | (blk[1] << 16) | (blk[2] << 8) | blk[3]
    s1 = (blk[4] << 24) | (blk[5] << 16) | (blk[6] << 8) | blk[7]
    s2 = (blk[8] << 24) | (blk[9] << 16) | (blk[10] << 8) | blk[11]
    s3 = (blk[12] << 24) | (blk[13] << 16) | (blk[14] << 8) | blk[15]
    s0 ^= rk[4 * nr + 0]
    s1 ^= rk[4 * nr + 1]
    s2 ^= rk[4 * nr + 2]
    s3 ^= rk[4 * nr + 3]
    for rnd in range(nr - 1, 0, -1):
        t0 = _TD0[(s0 >> 24) & 0xff] ^ _TD1[(s3 >> 16) & 0xff] ^ _TD2[(s2 >> 8) & 0xff] ^ _TD3[s1 & 0xff] ^ rk[4 * rnd + 0]
        t1 = _TD0[(s1 >> 24) & 0xff] ^ _TD1[(s0 >> 16) & 0xff] ^ _TD2[(s3 >> 8) & 0xff] ^ _TD3[s2 & 0xff] ^ rk[4 * rnd + 1]
        t2 = _TD0[(s2 >> 24) & 0xff] ^ _TD1[(s1 >> 16) & 0xff] ^ _TD2[(s0 >> 8) & 0xff] ^ _TD3[s3 & 0xff] ^ rk[4 * rnd + 2]
        t3 = _TD0[(s3 >> 24) & 0xff] ^ _TD1[(s2 >> 16) & 0xff] ^ _TD2[(s1 >> 8) & 0xff] ^ _TD3[s0 & 0xff] ^ rk[4 * rnd + 3]
        s0, s1, s2, s3 = t0, t1, t2, t3
    t0 = ((_INV_SBOX[(s0 >> 24) & 0xff] << 24) | (_INV_SBOX[(s3 >> 16) & 0xff] << 16) | (_INV_SBOX[(s2 >> 8) & 0xff] << 8) | _INV_SBOX[s1 & 0xff]) ^ rk[0]
    t1 = ((_INV_SBOX[(s1 >> 24) & 0xff] << 24) | (_INV_SBOX[(s0 >> 16) & 0xff] << 16) | (_INV_SBOX[(s3 >> 8) & 0xff] << 8) | _INV_SBOX[s2 & 0xff]) ^ rk[1]
    t2 = ((_INV_SBOX[(s2 >> 24) & 0xff] << 24) | (_INV_SBOX[(s1 >> 16) & 0xff] << 16) | (_INV_SBOX[(s0 >> 8) & 0xff] << 8) | _INV_SBOX[s3 & 0xff]) ^ rk[2]
    t3 = ((_INV_SBOX[(s3 >> 24) & 0xff] << 24) | (_INV_SBOX[(s2 >> 16) & 0xff] << 16) | (_INV_SBOX[(s1 >> 8) & 0xff] << 8) | _INV_SBOX[s0 & 0xff]) ^ rk[3]
    out = bytearray(16)
    for i, w in enumerate((t0, t1, t2, t3)):
        out[4 * i] = (w >> 24) & 0xff
        out[4 * i + 1] = (w >> 16) & 0xff
        out[4 * i + 2] = (w >> 8) & 0xff
        out[4 * i + 3] = w & 0xff
    return bytes(out)


_FAST_AES = [None]


def _aes_cbc_dec_fast(data, key, iv):
    mode = _FAST_AES[0]
    if mode is None:
        mode = "pure"
        try:
            from java import jclass
            _FAST_AES.append((jclass("javax.crypto.Cipher"),
                              jclass("javax.crypto.spec.SecretKeySpec"),
                              jclass("javax.crypto.spec.IvParameterSpec")))
            mode = "javax"
        except Exception:
            try:
                import ctypes
                import ctypes.util
                lib = None
                for name in ("libcrypto.so", ctypes.util.find_library("crypto")):
                    if name:
                        try:
                            lib = ctypes.CDLL(name)
                            break
                        except Exception:
                            pass
                if lib is not None and hasattr(lib, "AES_cbc_encrypt"):
                    lib.AES_set_decrypt_key.argtypes = [
                        ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p]
                    lib.AES_cbc_encrypt.argtypes = [
                        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t,
                        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
                    _FAST_AES.append((ctypes, lib))
                    mode = "ctypes"
            except Exception:
                pass
        _FAST_AES[0] = mode
    if mode == "javax":
        try:
            Cipher, SecretKeySpec, IvParameterSpec = _FAST_AES[1]
            cipher = Cipher.getInstance("AES/CBC/PKCS5Padding")
            cipher.init(2, SecretKeySpec(bytes(key), "AES"),
                        IvParameterSpec(bytes(iv)))
            return bytes(cipher.doFinal(bytes(data)))
        except Exception:
            _FAST_AES[0] = "pure"
            return None
    if mode == "ctypes":
        try:
            ctypes, lib = _FAST_AES[1]
            ks = ctypes.create_string_buffer(244)
            key_buf = ctypes.create_string_buffer(bytes(key), len(key))
            if lib.AES_set_decrypt_key(key_buf, len(key) * 8, ks) != 0:
                raise ValueError("key")
            data_buf = ctypes.create_string_buffer(bytes(data), len(data))
            iv_buf = ctypes.create_string_buffer(bytes(iv), len(iv))
            out = ctypes.create_string_buffer(len(data))
            lib.AES_cbc_encrypt(data_buf, out, len(data), ks, iv_buf, 0)
            return _pkcs7_unpad(out.raw)
        except Exception:
            _FAST_AES[0] = "pure"
            return None
    return None


def _aes_cbc_dec(data, key, iv):
    fast = _aes_cbc_dec_fast(data, key, iv)
    if fast is not None:
        return fast
    rk, nr = _dec_round_keys(key)
    out = bytearray()
    prev = iv
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        dec = _dec_block_t(blk, rk, nr)
        out += bytes(dec[j] ^ prev[j] for j in range(16))
        prev = blk
    return _pkcs7_unpad(out)


def _decrypt_cover(b64text):
    try:
        ct = base64.b64decode(b64text.strip())
    except Exception:
        return None
    try:
        plain = _aes_cbc_dec(ct, _COVER_KEY, _COVER_IV)
        text = plain.decode("utf-8", "ignore")
    except Exception:
        return None
    if "," in text:
        text = text.split(",", 1)[1]
    try:
        img = base64.b64decode(text.strip())
    except Exception:
        return None
    if img[:4] in (b"RIFF", b"\xff\xd8\xff\xe0", b"\xff\xd8\xff\xe1", b"\x89PNG"):
        return img
    return None


                                                                       
class _Resp(object):
    def __init__(self, status_code, body, complete=True):
        self.status_code = status_code
        self.content = body
        self.text = body.decode("utf-8", "ignore")
        self.complete = complete


_POOL = {}
_POOL_LOCK = threading.Lock()
_POOL_OFF_UNTIL = [0.0]
_HTTP_CLIENT = [None]


def _has_proxy_env():
    for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY",
              "all_proxy", "ALL_PROXY"):
        if os.environ.get(k):
            return True
    return False


def _gunzip(body):
    try:
        return gzip.decompress(body), True
    except Exception:
        pass
    try:
        import zlib
        d = zlib.decompressobj(31)
        out = d.decompress(body)
        out += d.flush()
        return out, False
    except Exception:
        return b"", False


def _finish_body(body, encoding, complete):
    if encoding and "gzip" in encoding:
        body, ok = _gunzip(body)
        complete = complete and ok
    return body, complete


def _read_body(resp):
    chunks = []
    complete = True
    try:
        while True:
            chunk = resp.read(16384)
            if not chunk:
                break
            chunks.append(chunk)
    except Exception as _e:
        complete = False
        partial = getattr(_e, "partial", b"") or b""
        if partial:
            chunks.append(partial)
    return b"".join(chunks), complete


def _pool_get(url, timeout):
    if _has_proxy_env():
        return None
    import time as _t
    if _t.time() < _POOL_OFF_UNTIL[0]:
        return None
    try:
        if _HTTP_CLIENT[0] is None:
            import http.client
            _HTTP_CLIENT[0] = http.client
        hc = _HTTP_CLIENT[0]
        parts = urllib.parse.urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            return None
        key = (parts.scheme, parts.hostname, parts.port)
        conn = None
        with _POOL_LOCK:
            bucket = _POOL.get(key)
            if bucket:
                conn = bucket.pop()
        if conn is None:
            if parts.scheme == "https":
                conn = hc.HTTPSConnection(parts.hostname, parts.port or 443,
                                          timeout=timeout, context=_SSL_CTX)
            else:
                conn = hc.HTTPConnection(parts.hostname, parts.port or 80,
                                         timeout=timeout)
        path = parts.path or "/"
        if parts.query:
            path += "?" + parts.query
        conn.request("GET", path, headers={
            "User-Agent": _UA, "Referer": _SITE + "/",
            "Accept-Encoding": "gzip", "Connection": "keep-alive"})
        resp = conn.getresponse()
        status = resp.status
        encoding = resp.getheader("Content-Encoding") or ""
        body, complete = _read_body(resp)
        if status != 200 or not complete or resp.will_close:
            try:
                conn.close()
            except Exception:
                pass
        else:
            with _POOL_LOCK:
                bucket = _POOL.setdefault(key, [])
                if len(bucket) < 8:
                    bucket.append(conn)
                else:
                    conn.close()
        if status != 200:
            return _Resp(status, b"", True)
        body, complete = _finish_body(body, encoding, complete)
        if not body:
            return None
        return _Resp(200, body, complete)
    except Exception:
        _POOL_OFF_UNTIL[0] = _t.time() + 30
        return None


def _http_get(url, timeout=6, tries=3, min_ok=0):
    best = None
    for _try in range(max(1, tries)):
        r = _http_get_once(url, timeout)
        if r is not None and r.status_code == 200:
            if r.complete or (min_ok and len(r.content) >= min_ok):
                return r
            if best is None or len(r.content) > len(best.content):
                best = r
    return best


def _http_get_once(url, timeout=6):
    r = _pool_get(url, timeout)
    if r is not None:
        return r
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": _UA, "Referer": _SITE + "/",
            "Accept-Encoding": "gzip", "Connection": "close"})
        with urllib.request.urlopen(req, timeout=timeout,
                                    context=_SSL_CTX) as resp:
            if resp.status != 200:
                return _Resp(resp.status, b"", True)
            body, complete = _read_body(resp)
            if not body:
                return None
            body, complete = _finish_body(
                body, resp.headers.get("Content-Encoding") or "", complete)
            if not body:
                return None
            return _Resp(200, body, complete)
    except Exception:
        return None


def _http_text(url, timeout=6, min_ok=0):
    r = _http_get(url, timeout=timeout, min_ok=min_ok)
    if r is None:
        return ""
    try:
        return r.text
    except Exception:
        return ""


def _http_text_full(url, timeout=6):
    r = _http_get(url, timeout=timeout)
    if r is None:
        return "", False
    return r.text, r.complete


import time as _time
_LIST_CACHE = {}
_ITEMS_CACHE = {}
_REFRESHING = set()
_FETCHING = {}
_FETCH_LOCK = threading.Lock()
_RAW_COVER = {}


def _list_html(url, ttl=180):
    now = _time.time()
    hit = _LIST_CACHE.get(url)
    if hit and now - hit[0] < ttl:
        return hit[1]
    html = _http_text(url)
    if html:
        if len(_LIST_CACHE) > 60:
            _LIST_CACHE.clear()
        _LIST_CACHE[url] = (now, html)
        return html
    return hit[1] if hit else ""


def _refresh_pics(items):
    for v in items or []:
        raw = _RAW_COVER.get(v.get("vod_id", ""))
        if raw:
            v["vod_pic"] = _cover_url(raw)
    return items


def _fetch_items(url):
    with _FETCH_LOCK:
        ev = _FETCHING.get(url)
        if ev is None:
            ev = threading.Event()
            _FETCHING[url] = ev
            owner = True
        else:
            owner = False
    if not owner:
        ev.wait(timeout=10)
        hit = _ITEMS_CACHE.get(url)
        return hit[1] if hit else []
    try:
        html, complete = _http_text_full(url)
        items = _parse_list(html)
        if not complete and len(items) < 10:
            html2, complete2 = _http_text_full(url)
            items2 = _parse_list(html2)
            if len(items2) > len(items):
                html, items, complete = html2, items2, complete2
        if items and (complete or len(items) >= 15):
            if len(_ITEMS_CACHE) > 60:
                _ITEMS_CACHE.clear()
            _ITEMS_CACHE[url] = (_time.time(), items)
            _LIST_CACHE[url] = (_time.time(), html)
        return items
    finally:
        with _FETCH_LOCK:
            _FETCHING.pop(url, None)
        ev.set()


def _list_items(url, ttl=180):
    now = _time.time()
    hit = _ITEMS_CACHE.get(url)
    if hit and now - hit[0] < ttl:
        return _refresh_pics(hit[1])
    if hit:
        if url not in _REFRESHING:
            _REFRESHING.add(url)

            def _bg():
                try:
                    _fetch_items(url)
                except Exception:
                    pass
                finally:
                    _REFRESHING.discard(url)

            threading.Thread(target=_bg, daemon=True).start()
        return _refresh_pics(hit[1])
    items = _fetch_items(url)
    return _refresh_pics(items)


_PAGES_PER = 8
_MERGED_CACHE = {}


def _merged_items(tid, pg):
    key = (str(tid), pg)
    now = _time.time()
    hit = _MERGED_CACHE.get(key)
    if hit and now - hit[0] < 180 and (len(hit[1]) >= 60 or now - hit[0] < 20):
        return _refresh_pics(list(hit[1]))
    start = (pg - 1) * _PAGES_PER + 1
    results = {}

    def _one(sp):
        try:
            results[sp] = _list_items(_list_url(str(tid), sp))
        except Exception:
            results[sp] = []

    _one(start)
    if not results.get(start):
        try:
            results[start] = _fetch_items(_list_url(str(tid), start))
        except Exception:
            pass
    ts = [threading.Thread(target=_one, args=(sp,), daemon=True)
          for sp in range(start + 1, start + _PAGES_PER)]
    for t in ts:
        t.start()
    deadline = _time.time() + 12
    for t in ts:
        t.join(timeout=max(0.1, deadline - _time.time()))
    out = []
    seen = set()
    for sp in range(start, start + _PAGES_PER):
        for v in results.get(sp) or []:
            vid = v.get("vod_id", "")
            if vid and vid in seen:
                continue
            seen.add(vid)
            out.append(v)
    if out:
        if len(_MERGED_CACHE) > 40:
            _MERGED_CACHE.clear()
        _MERGED_CACHE[key] = (_time.time(), out)
        return _refresh_pics(list(out))
    if hit:
        return _refresh_pics(list(hit[1]))
    return []


def _prefetch_merged(tid, pg):
    if (str(tid), pg) in _MERGED_CACHE:
        return

    def _bg():
        try:
            _time.sleep(2.0)
            _merged_items(tid, pg)
        except Exception:
            pass

    threading.Thread(target=_bg, daemon=True).start()

def _prefetch_page(tid, pg):
    url = _list_url(str(tid), pg)
    if not url or url in _ITEMS_CACHE:
        return

    def _bg():
        try:
            _time.sleep(2.0)
            _list_items(url)
        except Exception:
            pass

    threading.Thread(target=_bg, daemon=True).start()


_DETAIL_CACHE = {}


def _detail_cached(vid, res):
    if len(_DETAIL_CACHE) > 50:
        _DETAIL_CACHE.clear()
    _DETAIL_CACHE[vid] = (_time.time(), res)
    return res


def _head_ok(url, timeout=4):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": _UA})
        with urllib.request.urlopen(req, timeout=timeout,
                                    context=_SSL_CTX) as resp:
            if resp.status == 200 and resp.read(256).startswith(b"#EXTM3U"):
                return True
            return None
    except urllib.error.HTTPError as e:
        return False if e.code in (403, 404, 410) else None
    except Exception:
        return None


def _info_lines(vid):
    data = urllib.parse.urlencode({"id": vid}).encode()
    for _try in range(3):
        try:
            req = urllib.request.Request(
                _SITE + "/index/movie/info.html", data=data, headers={
                    "User-Agent": _UA,
                    "Referer": "%s/index/movie/play/id/%s.html" % (_SITE, vid),
                    "X-Requested-With": "XMLHttpRequest",
                    "Content-Type": "application/x-www-form-urlencoded"})
            with urllib.request.urlopen(req, timeout=6,
                                        context=_SSL_CTX) as resp:
                body, _complete = _read_body(resp)
            obj = json.loads(body.decode("utf-8", "ignore"))
            if obj.get("code") != 1:
                return []
            out = []
            for it in obj.get("data") or []:
                name = str(it.get("name") or "播放")
                url = str(it.get("url") or "")
                if url.startswith("http"):
                    out.append((name, url))
            return out
        except Exception:
            continue
    return []


def _probe_retry(url):
    r = _head_ok(url, timeout=3)
    if r is None:
        r = _head_ok(url, timeout=3)
    return r


def _old_lines(date, mid):
    import datetime as _dt
    try:
        base = _dt.datetime.strptime(str(date), "%Y%m%d").date()
    except Exception:
        return []
    uncertain = []
    for off in (-1, 0, 1, -2, 2, -3, 3):
        ds = (base + _dt.timedelta(days=off)).strftime("%Y%m%d")
        url = "%s/%s/%s/%s.m3u8" % (_M3U8_HOST, ds, mid, mid)
        r = _probe_retry(url)
        if r is True:
            return [("720P", url)]
        if r is None:
            uncertain.append(url)
    if uncertain:
        return [("720P", uncertain[0])]
    ds = (base - _dt.timedelta(days=1)).strftime("%Y%m%d")
    return [("720P", "%s/%s/%s/%s.m3u8" % (_M3U8_HOST, ds, mid, mid))]


def _detail_html(vid):
    url = "%s/index/movie/play/id/%s.html" % (_SITE, vid)
    best = ""
    for _try in range(4):
        html, complete = _http_text_full(url)
        if len(html or "") > len(best):
            best = html
        if complete or "_preview" in best or 'thumb:"' in best:
            break
    return best


_COVER_PORT = [0]
_COVER_CACHE = {}
_COVER_FETCHING = {}
_COVER_FETCH_LOCK = threading.Lock()


_PROXY_PREFIX = [""]


def _cover_url(raw_url):
    if not raw_url:
        return ""
    prefix = _PROXY_PREFIX[0]
    if prefix:
        sep = "&" if "?" in prefix else "?"
        return prefix + sep + "type=pic&u=" + urllib.parse.quote(raw_url, safe="")
    port = _COVER_PORT[0]
    if port:
        return "http://127.0.0.1:%d/cover?u=%s" % (
            port, urllib.parse.quote(raw_url, safe=""))
    return "http://127.0.0.1:9978/proxy?do=py&type=pic&u=" + urllib.parse.quote(
        raw_url, safe="")


def _get_cover(u):
    img = _COVER_CACHE.get(u)
    if img:
        return img
    with _COVER_FETCH_LOCK:
        ev = _COVER_FETCHING.get(u)
        if ev is None:
            ev = threading.Event()
            _COVER_FETCHING[u] = ev
            owner = True
        else:
            owner = False
    if not owner:
        ev.wait(timeout=12)
        return _COVER_CACHE.get(u)
    try:
        img = None
        for _try in range(2):
            r = _http_get(u, timeout=5, tries=1)
            if r is not None:
                img = _decrypt_cover(r.text)
                if img:
                    break
        if not img:
            return None
        if len(_COVER_CACHE) > 400:
            _COVER_CACHE.clear()
        _COVER_CACHE[u] = img
        return img
    finally:
        with _COVER_FETCH_LOCK:
            _COVER_FETCHING.pop(u, None)
        ev.set()


import queue as _queue
_COVER_Q = _queue.Queue()
_COVER_INFLIGHT = set()
_COVER_WORKERS = [False]
_COVER_LOCK = threading.Lock()


def _cover_workers():
    with _COVER_LOCK:
        if _COVER_WORKERS[0]:
            return
        _COVER_WORKERS[0] = True

    def _worker():
        while True:
            u = _COVER_Q.get()
            try:
                _get_cover(u)
            except Exception:
                pass
            finally:
                with _COVER_LOCK:
                    _COVER_INFLIGHT.discard(u)
                _COVER_Q.task_done()

    for _i in range(6):
        threading.Thread(target=_worker, daemon=True).start()


def _prefetch_covers(items, cap=18):
    try:
        urls = []
        for v in items or []:
            raw = _RAW_COVER.get(v.get("vod_id", ""))
            if not raw:
                m = re.search(r"[?&]u=([^&]+)", v.get("vod_pic", ""))
                raw = urllib.parse.unquote(m.group(1)) if m else ""
            if raw and raw not in _COVER_CACHE:
                urls.append(raw)
            if len(urls) >= cap:
                break
        if not urls:
            return
        _cover_workers()
        with _COVER_LOCK:
            for u in urls:
                if u not in _COVER_INFLIGHT:
                    _COVER_INFLIGHT.add(u)
                    _COVER_Q.put(u)
    except Exception:
        pass


def _start_cover_server():
    if _COVER_PORT[0] or BaseHTTPRequestHandler is None:
        return
    if ThreadingHTTPServer is None:
        return
    for port in range(10040, 10061):
        try:
            class _H(BaseHTTPRequestHandler):
                def log_message(self, *a):
                    pass

                def do_GET(self):
                    try:
                        qs = urllib.parse.urlparse(self.path).query
                        u = urllib.parse.parse_qs(qs).get("u", [""])[0]
                        if not u:
                            raise ValueError("no url")
                        img = _get_cover(u)
                        if not img:
                            raise ValueError("fetch/decrypt failed")
                        ctype = "image/webp" if img[:4] == b"RIFF" else (
                            "image/jpeg" if img[:3] == b"\xff\xd8\xff" else
                            "image/png")
                        self.send_response(200)
                        self.send_header("Content-Type", ctype)
                        self.send_header("Content-Length", str(len(img)))
                        self.end_headers()
                        self.wfile.write(img)
                    except Exception:
                        try:
                            self.send_response(404)
                            self.end_headers()
                        except Exception:
                            pass

                                             
            srv = ThreadingHTTPServer(("127.0.0.1", port), _H)
            srv.daemon_threads = True
            _COVER_PORT[0] = port
            t = threading.Thread(target=srv.serve_forever, daemon=True)
            t.start()
            return
        except Exception:
            continue


                                                                       
_CARD_RE = re.compile(
    r'<a[^>]+class="item[^"]*"[^>]*href="(/index/movie/play/id/(\d+)\.html)"'
    r'[^>]*title="([^"]*)"[^>]*>.*?<img[^>]+data-src="([^"]+)"',
    re.S)


def _parse_list(html):
    out = []
    seen = set()
    for m in _CARD_RE.finditer(html or ""):
        vid = m.group(2)
        title = (m.group(3) or "").strip()
        cover = m.group(4) or ""
        if not vid or not title or vid in seen:
            continue
        seen.add(vid)
        if cover:
            _RAW_COVER[vid] = cover
        vip = "VIP" if "icon-free" in html[max(0, m.start()):m.end() + 200] else ""
        out.append({
            "vod_id": vid,
            "vod_name": title,
            "vod_pic": _cover_url(cover),
            "vod_remarks": vip,
        })
    for m in re.finditer(
            r'href="/index/movie/play/id/(\d+)\.html"([^>]*)>(.*?)</a>',
            html or "", re.S):
        vid = m.group(1)
        if vid in seen:
            continue
        attrs, inner = m.group(2), m.group(3)
        tm = re.search(r'title="([^"]+)"', attrs) or re.search(
            r'alt="([^"]+)"', inner)
        title = (tm.group(1) if tm else "").strip()
        if not title:
            title = re.sub(r"<[^>]+>", " ", inner)
            title = " ".join(title.split())[:60]
        if not title:
            continue
        cm = re.search(r'data-src="([^"]+)"', inner) or re.search(
            r'src="([^"]+)"', inner)
        cover = cm.group(1) if cm else ""
        seen.add(vid)
        if cover:
            _RAW_COVER[vid] = cover
        vip = "VIP" if "icon-free" in html[max(0, m.start()):m.end() + 200] else ""
        out.append({
            "vod_id": vid,
            "vod_name": title,
            "vod_pic": _cover_url(cover),
            "vod_remarks": vip,
        })
    return out


def _list_url(tid, pg):
    kind = None
    cid = None
    if tid in ("new", "recommend"):
        kind = "index"
    elif tid.startswith("cat:"):
        kind = "cat"
        cid = tid[4:]
    elif tid.startswith("ch:"):
        kind = "ch"
        cid = tid[3:]
    if kind == "index":
        return "%s/index/index/index.html?type=%s&page=%d" % (_SITE, tid, pg)
    if kind == "cat":
        return "%s/index/categories/movies.html?id=%s&page=%d" % (_SITE, cid, pg)
    if kind == "ch":
        return "%s/index/channel/movies.html?id=%s&page=%d" % (_SITE, cid, pg)
    return ""


                                                                     
_DETAIL_RAW = {}
_PREWARMED = [False]
_DETAIL_PREFETCHING = set()
_DETAIL_FETCHING = {}
_DETAIL_FETCH_LOCK = threading.Lock()


def _prefetch_details(items, cap=4):
    vids = []
    for v in items or []:
        vid = v.get("vod_id", "")
        if vid and vid not in _DETAIL_CACHE and vid not in _DETAIL_PREFETCHING:
            vids.append(vid)
        if len(vids) >= cap:
            break
    if not vids:
        return
    for vid in vids:
        _DETAIL_PREFETCHING.add(vid)

    def _bg():
        try:
            _time.sleep(0.4)
            sp = Spider()
            for vid in vids:
                try:
                    sp.detailContent([vid])
                except Exception:
                    pass
                finally:
                    _DETAIL_PREFETCHING.discard(vid)
        except Exception:
            for vid in vids:
                _DETAIL_PREFETCHING.discard(vid)

    threading.Thread(target=_bg, daemon=True).start()


def _prewarm():
    if _PREWARMED[0]:
        return
    _PREWARMED[0] = True

    def _bg():
        try:
            items = _list_items(_list_url("new", 1))
            _prefetch_covers(items, cap=18)
            _merged_items("new", 1)
        except Exception:
            pass

    threading.Thread(target=_bg, daemon=True).start()


def _probe_qualities(m3u8_fn):
    results = {}

    def _one(q):
        try:
            results[q] = _head_ok(m3u8_fn(q), timeout=3.5)
        except Exception:
            results[q] = None

    ts = [threading.Thread(target=_one, args=(q,), daemon=True)
          for q in ("1080P", "720P", "480P", "360P")]
    for t in ts:
        t.start()
    deadline = _time.time() + 4.5
    for t in ts:
        t.join(timeout=max(0.1, deadline - _time.time()))
    return results


class Spider(base.spider.Spider):
    def getName(self, *args, **kwargs):
        return "9sex"

    def init(self, extend="", *args, **kwargs):
        self._bind_proxy()
        try:
            _start_cover_server()
        except Exception:
            pass
        _prewarm()
        return {"code": 0, "msg": "init ok"}

    def homeContent(self, filter=False, *args, **kwargs):
        self._bind_proxy()
        classes = [{"type_id": tid, "type_name": name}
                   for tid, name, _k in _CATS]
        _prewarm()
        return {"class": classes, "list": [], "filters": {}}

    def homeVideoContent(self, *args, **kwargs):
        self._bind_proxy()
        _prewarm()
        hit = _ITEMS_CACHE.get(_list_url("new", 1))
        if hit:
            return {"list": _refresh_pics(list(hit[1][:20]))}
        return {"list": []}

    def categoryContent(self, tid, pg=1, filter=False, extend=None, *args, **kwargs):
        self._bind_proxy()
        try:
            pg = int(pg)
        except Exception:
            pg = 1
        if pg < 1:
            pg = 1
        url = _list_url(str(tid), pg)
        if not url:
            return {"list": []}
        items = _merged_items(str(tid), pg)
        _prefetch_covers(items, cap=30)
        if items:
            _prefetch_merged(tid, pg + 1)
            _prefetch_details(items)
        return {"page": pg, "pagecount": 9999, "limit": len(items) or 90,
                "total": 9999, "list": items}

    def detailContent(self, ids, *args, **kwargs):
        try:
            if isinstance(ids, (list, tuple)):
                vid = str(ids[0]).strip() if ids else ""
            else:
                vid = str(ids).strip()
        except Exception:
            vid = ""
        if not vid:
            return {"list": []}
        hit = _DETAIL_CACHE.get(vid)
        if hit and _time.time() - hit[0] < 600:
            return self._detail_inner(ids)
        with _DETAIL_FETCH_LOCK:
            ev = _DETAIL_FETCHING.get(vid)
            if ev is None:
                ev = threading.Event()
                _DETAIL_FETCHING[vid] = ev
                owner = True
            else:
                owner = False
        if not owner:
            ev.wait(timeout=15)
            hit = _DETAIL_CACHE.get(vid)
            if hit:
                return self._detail_inner(ids)
            return self.detailContent(ids)
        try:
            return self._detail_inner(ids)
        finally:
            with _DETAIL_FETCH_LOCK:
                _DETAIL_FETCHING.pop(vid, None)
            ev.set()

    def _detail_inner(self, ids, *args, **kwargs):
        self._bind_proxy()
        try:
            if isinstance(ids, (list, tuple)):
                vid = str(ids[0]).strip() if ids else ""
            else:
                vid = str(ids).strip()
            if not vid:
                return {"list": []}
        except Exception:
            return {"list": []}
        hit = _DETAIL_CACHE.get(vid)
        if hit and _time.time() - hit[0] < 600:
            raw = _DETAIL_RAW.get(vid) or _RAW_COVER.get(vid)
            if raw and hit[1].get("list"):
                hit[1]["list"][0]["vod_pic"] = _cover_url(raw)
            return hit[1]
        html = _detail_html(vid)
        if not html:
            lines = _info_lines(vid)
            if not lines:
                cm0 = re.search(r"movies/(\d{8})/(\d+)/",
                                _RAW_COVER.get(vid, ""))
                if cm0:
                    lines = _old_lines(cm0.group(1), cm0.group(2))
            if lines:
                return {"list": [{
                    "vod_id": vid, "vod_name": vid,
                    "vod_pic": _cover_url(_RAW_COVER.get(vid, "")),
                    "vod_remarks": "",
                    "vod_play_from": "$$$".join(n for n, u in lines),
                    "vod_play_url": "$$$".join(
                        "%s$%s" % (n, u) for n, u in lines)}]}
            return {"list": []}
        title = ""
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        if m:
            title = m.group(1).strip()
        vip = ""
        if re.search(r"var is_vip\s*=\s*'1'", html):
            vip = "VIP"
        cover = ""
        cm = re.search(r'data-src="(https?://[^"]*?\.webp\.txt)"', html) or re.search(r'thumb:"(https?://[^"]*?\.webp\.txt)"', html)
        if cm:
            _DETAIL_RAW[vid] = cm.group(1)
            _RAW_COVER[vid] = cm.group(1)
            cover = _cover_url(cm.group(1))
                                                 
                                                       
                                      
        pm = re.search(r"movies/(\d{8})/(\d+)/([0-9a-f]{32})_preview\.jpg\.txt",
                       html)
        if not pm:
            pm = re.search(r"movies/(\d{8})/(\d+)/([0-9a-f]{32})_preview",
                           html)
        if not cover and _RAW_COVER.get(vid):
            cover = _cover_url(_RAW_COVER[vid])
        play_from = []
        play_url = []
        if pm:
            date, mid, hexv = pm.group(1), pm.group(2), pm.group(3)
            for q in ("720P", "1080P", "480P", "360P"):
                uq = "%s/%s/%s/%s/%s_%s.m3u8" % (
                    _M3U8_HOST, date, mid, q, hexv, q)
                if _head_ok(uq, timeout=2.5) is not False:
                    play_from.append(q)
                    play_url.append("%s$%s" % (q, uq))
                if len(play_url) >= 2:
                    break
        if not play_url and not vip:
            for name, url in _info_lines(vid):
                play_from.append(name)
                play_url.append("%s$%s" % (name, url))
        if not play_url and not pm:
            html2 = _detail_html(vid)
            cm3 = re.search(
                r'data-src="(https?://[^"]*?\.webp\.txt)"', html2 or "") or re.search(r'thumb:"(https?://[^"]*?\.webp\.txt)"', html2 or "")
            if cm3:
                _DETAIL_RAW[vid] = cm3.group(1)
                _RAW_COVER[vid] = cm3.group(1)
                if not cover:
                    cover = _cover_url(cm3.group(1))
            pm2 = re.search(
                r"movies/(\d{8})/(\d+)/([0-9a-f]{32})_preview",
                html2 or "")
            if pm2:
                date, mid, hexv = pm2.group(1), pm2.group(2), pm2.group(3)
                play_from = ["720P", "360P"]
                play_url = [
                    "720P$%s/%s/%s/720P/%s_720P.m3u8" % (
                        _M3U8_HOST, date, mid, hexv),
                    "360P$%s/%s/%s/360P/%s_360P.m3u8" % (
                        _M3U8_HOST, date, mid, hexv)]
        if not play_url:
            raw = _DETAIL_RAW.get(vid) or _RAW_COVER.get(vid) or ""
            cm2 = re.search(r"movies/(\d{8})/(\d+)/", raw) or pm
            if cm2:
                for name, url in _old_lines(cm2.group(1), cm2.group(2)):
                    play_from.append(name)
                    play_url.append("%s$%s" % (name, url))
        if not play_url:
            return {"list": []}
        return _detail_cached(vid, {"list": [{
            "vod_id": vid,
            "vod_name": title,
            "vod_pic": cover,
            "vod_remarks": vip,
            "vod_play_from": "$$$".join(play_from),
            "vod_play_url": "$$$".join(play_url),
        }]})

    def searchContent(self, key, quick=False, pg=1, *args, **kwargs):
        self._bind_proxy()
        try:
            pg = int(pg)
        except Exception:
            pg = 1
        if pg < 1:
            pg = 1
        q = urllib.parse.quote(key)
        url = "%s/index/index/search.html?keyword=%s&page=%d" % (_SITE, q, pg)
        items = _list_items(url)
        _prefetch_covers(items)
        if items:
            _prefetch_details(items)
        return {"page": pg, "pagecount": 9999, "limit": len(items) or 90,
                "total": 9999, "list": items}

    def playerContent(self, flag, id, vipFlags=None, *args, **kwargs):
        url = (id or "").strip()
        if url.startswith("http"):
            if url.endswith(".m3u8") or ".m3u8?" in url:
                return {"parse": 0, "jx": 0, "url": url,
                        "header": {"User-Agent": _UA}}
                                             
            return {"parse": 1, "jx": 0, "url": url,
                    "header": {"Referer": _SITE + "/", "User-Agent": _UA}}
        return {"parse": 0, "jx": 0, "url": url, "header": {"Referer": _SITE + "/", "User-Agent": _UA}}

    def _bind_proxy(self):
        if _PROXY_PREFIX[0]:
            return
        for name in ("getProxyUrl", "proxyUrl", "getProxyURL"):
            try:
                fn = getattr(self, name, None)
                if callable(fn):
                    val = fn() or ""
                    if str(val).startswith("http"):
                        _PROXY_PREFIX[0] = str(val)
                        return
            except Exception:
                pass

    def destroy(self, *args, **kwargs):
        pass

    def proxy(self, params=None, *args, **kwargs):
        return self.localProxy(params)

    def localProxy(self, params=None, *args, **kwargs):
        try:
            if isinstance(params, str):
                params = dict(urllib.parse.parse_qsl(params.lstrip("?")))
            params = params or {}
            u = params.get("u") or params.get("url") or ""
            if isinstance(u, (list, tuple)):
                u = u[0] if u else ""
            u = urllib.parse.unquote(str(u))
            if not u:
                return [404, "text/plain", b"", {}]
            img = _get_cover(u)
            if not img:
                return [404, "text/plain", b"", {}]
            ctype = "image/webp" if img[:4] == b"RIFF" else (
                "image/jpeg" if img[:3] == b"\xff\xd8\xff" else "image/png")
            return [200, ctype, img, {}]
        except Exception:
            return [404, "text/plain", b"", {}]

    def isVideoFormat(self, url="", *args, **kwargs):
        u = str(url).lower()
        return any(x in u for x in (".m3u8", ".mp4", ".mkv", ".flv", ".ts"))

    def manualVideoCheck(self, *args, **kwargs):
        return False

    def getDependence(self, *args, **kwargs):
        return []

    def action(self, *args, **kwargs):
        return {}

    def liveContent(self, *args, **kwargs):
        return {"list": []}
