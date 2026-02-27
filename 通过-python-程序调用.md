# 通过 Python 程序调用

可以通过 Python 程序调用表情制作函数。

## 安装

```bash
pip install meme-generator
```

## 最小示例

```python
from meme_generator import Image, get_meme


def main():
    meme = get_meme("petpet")
    if meme is None:
        raise RuntimeError("meme not found: petpet")

    with open("avatar.jpg", "rb") as f:
        data = f.read()

    result = meme.generate([Image("test", data)], [], {"circle": True})

    if isinstance(result, bytes):
        with open("result.gif", "wb") as f:
            f.write(result)
    else:
        raise RuntimeError(str(result))


if __name__ == "__main__":
    main()
```

## 常用接口

```python
from meme_generator import (
    MemeSortBy,
    get_meme_keys,
    get_memes,
    get_version,
    search_memes,
)


print(get_version())
print(get_meme_keys(MemeSortBy.Key, False)[:10])
print(len(get_memes(MemeSortBy.DateModified, True)))
print(search_memes("摸", True))
```

## 预览图生成

```python
from meme_generator import get_meme


def main():
    meme = get_meme("petpet")
    if meme is None:
        raise RuntimeError("meme not found: petpet")

    result = meme.generate_preview({"circle": True})

    if isinstance(result, bytes):
        with open("preview.gif", "wb") as f:
            f.write(result)
    else:
        raise RuntimeError(str(result))


if __name__ == "__main__":
    main()
```

更完整的使用方式可以参考 [nonebot-plugin-memes](https://github.com/MemeCrafters/nonebot-plugin-memes)
