可以通过 python 程序调用表情制作的函数，如：

```python
from meme_generator import Image, get_meme


def main():
    meme = get_meme("petpet")
    with open("avatar.jpg", "rb") as f:
        data = f.read()
    result = meme.generate([Image("test", data)], [], {"circle": True})

    if isinstance(result, bytes):
        with open("result.gif", "wb") as f:
            f.write(result)


if __name__ == "__main__":
    main()
```

更完整的使用方式可以参考 [nonebot-plugin-memes](https://github.com/MemeCrafters/nonebot-plugin-memes)
