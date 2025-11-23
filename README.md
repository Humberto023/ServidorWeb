# Servidor Web Simples em Python

Um servidor web básico que serve arquivos HTML através do protocolo HTTP.

## Como Usar

1. Coloque seus arquivos HTML na mesma pasta do `main.py`
2. Execute o servidor:
```bash
python main.py
```
3. Abra seu navegador e acesse:
```
http://localhost:3000/nomedoarquivo.html
```

## Exemplo

Se você tiver um arquivo chamado `index.html`, acesse:
```
http://localhost:3000/index.html
```

## O que o servidor faz?

- Escuta conexões na porta **3000**
- Recebe requisições HTTP do navegador
- Busca o arquivo solicitado
- Retorna o conteúdo do arquivo (código 200)
- Se o arquivo não existir, retorna erro 404

## Para Parar o Servidor

Pressione `Ctrl + C` no terminal.
