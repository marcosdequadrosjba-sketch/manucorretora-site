"""Avisa o Bing (e, por ele, o ChatGPT e o Copilot) das páginas novas, pelo protocolo IndexNow.

Roda no GitHub Actions depois da publicação. Compara o sitemap que estava no ar com o novo
e envia só os endereços novos. Na execução manual (workflow_dispatch), envia todos.
O Google não usa o IndexNow: ele lê o sitemap sozinho.
"""
import json, os, re, sys, urllib.request

SITE = "https://manucorretora.com.br"
HOST = "manucorretora.com.br"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def urls(xml):
    return re.findall(r"<loc>(.*?)</loc>", xml or "")


def main():
    novo, antigo = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
    chave = next(f[:-4] for f in os.listdir(RAIZ) if re.fullmatch(r"[0-9a-f]{32}\.txt", f))
    lista_nova = urls(open(novo, encoding="utf-8").read())
    lista_antiga = set(urls(open(antigo, encoding="utf-8").read())) if antigo and os.path.exists(antigo) else set()
    if os.environ.get("EVENTO") == "workflow_dispatch" or not lista_antiga:
        enviar = lista_nova
    else:
        enviar = [u for u in lista_nova if u not in lista_antiga]
        if enviar:
            enviar += [SITE + "/", SITE + "/blog/", SITE + "/sobre/"]
    if not enviar:
        print("IndexNow: nenhuma página nova.")
        return 0
    corpo = json.dumps({"host": HOST, "key": chave, "keyLocation": f"{SITE}/{chave}.txt", "urlList": sorted(set(enviar))}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=corpo, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: {len(set(enviar))} endereços enviados (HTTP {r.status}).")
    except Exception as ex:  # um aviso que falha não pode derrubar a publicação
        print(f"IndexNow: falhou ({ex}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
