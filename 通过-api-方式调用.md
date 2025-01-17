以下是简单的 python 调用示例：

```python
import base64
import httpx


def main():
    with open("test.gif", "rb") as f:
        base64_data = base64.b64encode(f.read()).decode()

    payload = {
        "images": [{"name": "test", "id": "image1"}],
        "image_data": [{"id": "image1", "base64_data": base64_data}],
        "texts": [],
        "options": {"circle": True},
    }

    url = "http://127.0.0.1:2233/memes/petpet/"
    resp = httpx.post(url, json=payload)
    if resp.status_code == 200:
        with open("result.gif", "wb") as f:
            f.write(resp.content)


if __name__ == "__main__":
    main()
```

更完整的使用方式可以参考 [nonebot-plugin-memes-api](https://github.com/noneplugin/nonebot-plugin-memes-api)
