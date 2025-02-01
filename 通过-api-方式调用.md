以下是简单的 python 调用示例：

```python
import base64
import httpx


def main():
    with open("test.png", "rb") as f:
        base64_data = base64.b64encode(f.read()).decode()

    payload = {
        "images": [{"name": "test", "id": "image1"}],
        "image_data": {"image1": base64_data},
        "texts": [],
        "options": {"circle": True},
    }

    url = "http://127.0.0.1:2233/memes/petpet"
    resp = httpx.post(url, json=payload)
    if resp.status_code == 200:
        with open("result.gif", "wb") as f:
            f.write(resp.content)


if __name__ == "__main__":
    main()
```

更完整的使用方式可以参考 [nonebot-plugin-memes-api](https://github.com/noneplugin/nonebot-plugin-memes-api)


## API 文档

### 获取版本号

> /meme/version

**请求方式：** GET

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/version'
```

响应示例：

```
0.2.0-beta.6
```
</details>

### 获取表情名列表

> /meme/keys

**请求方式：** GET

**json回复：** list(str)

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/keys'
```

响应示例：

```json
["5000choyen","abstinence","ace_attorney_dialog","acg_entrance","add_chaos","addiction","alike","alipay","always","always_like"]
```
</details>

### 获取表情信息列表

> /meme/infos

**请求方式：** GET

**json回复：** list(`MemeInfo`)

`MemeInfo` 对象：

| 字段          | 类型                 | 内容         | 备注 |
| ------------- | -------------------- | ------------ | ---- |
| key           | str                  | 表情名       |      |
| params        | `MemeParams`         | 表情参数信息 |      |
| keywords      | list(str)            | 表情关键词   |      |
| shortcuts     | list(`MemeShortcut`) | 表情快捷指令 |      |
| tags          | list(str)            | 表情标签     |      |
| date_created  | str                  | 表情创建时间 |      |
| date_modified | str                  | 表情修改时间 |      |

`MemeParams` 对象：

| 字段          | 类型               | 内容         | 备注 |
| ------------- | ------------------ | ------------ | ---- |
| min_images    | num                | 最小图片数目 |      |
| max_images    | num                | 最大图片数目 |      |
| min_texts     | num                | 最小文本数目 |      |
| max_texts     | num                | 最大文本数目 |      |
| default_texts | list(str)          | 默认文本     |      |
| options       | list(`MemeOption`) | 表情选项     |      |

`MemeOption` 对象：

| 字段         | 类型               | 内容               | 备注                                             |
| ------------ | ------------------ | ------------------ | ------------------------------------------------ |
| type         | str                | 选项类型           | 可能值有 `boolean`、`integer`、`float`、`string` |
| name         | str                | 选项名             |                                                  |
| default      | bool \| num \| str | 选项默认值         | 类型与选项类型对应                               |
| description  | str \| null        | 选项描述           |                                                  |
| parser_flags | `ParserFlags`      | 选项命令行解析标志 |                                                  |
| choices      | list(str) \| null  | 选项可选值         | 仅当选项类型为 `string` 时存在                   |
| minimum      | num \| null        | 选项最小值         | 仅当选项类型为 `integer` 和 `float` 时存在       |
| maximum      | num \| null        | 选项最大值         | 仅当选项类型为 `integer` 和 `float` 时存在       |

`ParserFlags` 对象：

| 字段          | 类型      | 内容           | 备注                                         |
| ------------- | --------- | -------------- | -------------------------------------------- |
| short         | bool      | 是否使用短标志 | 如选项名为 `circle`，表示是否使用 `-c`       |
| long          | bool      | 是否使用长标志 | 如选项名为 `circle`，表示是否使用 `--circle` |
| short_aliases | list(str) | 其他短标志     | 不含 `-`                                     |
| long_aliases  | list(str) | 其他长标志     | 不含 `--`                                    |

`MemeShortcut` 对象：

| 字段      | 类型        | 内容                           | 备注                                    |
| --------- | ----------- | ------------------------------ | --------------------------------------- |
| pattern   | str         | 快捷指令特征，可能为正则表达式 |                                         |
| humanized | str \| null | 快捷指令人类友好表示           |                                         |
| names     | list(str)   | 快捷指令指向的图片名           | 可能包含格式化标志，如 "{name}"         |
| texts     | list(str)   | 快捷指令指向的文本             | 可能包含格式化标志，如 "{text}"         |
| options   | dict        | 快捷指令指向的选项             | 选项值中可能包含格式化标志，如 "{name}" |

`MemeShortcut` 示例：

```json
{
    "pattern": "(?P<name>\S+)正在玩(?P<game>\S+)",
    "humanized": "xx正在玩xx",
    "names": ["{name}"],
    "texts": ["{game}"],
    "options": {}
}
```

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/infos'
```

响应示例：

```json
[
    {
        "key": "petpet",
        "params": {
            "min_images": 1,
            "max_images": 1,
            "min_texts": 0,
            "max_texts": 0,
            "default_texts": [],
            "options": [
                {
                    "type": "boolean",
                    "name": "circle",
                    "default": false,
                    "description": "是否将图片变为圆形",
                    "parser_flags": {
                        "short": true,
                        "long": true,
                        "short_aliases": [
                            "圆"
                        ],
                        "long_aliases": []
                    }
                }
            ]
        },
        "keywords": [
            "摸",
            "摸摸",
            "摸头",
            "rua"
        ],
        "shortcuts": [],
        "tags": [],
        "date_created": "2021-08-01T00:00:00+08:00",
        "date_modified": "2021-08-01T00:00:00+08:00"
    },
    {
        "key": "genshin_eat",
        "params": {
            "min_images": 1,
            "max_images": 1,
            "min_texts": 0,
            "max_texts": 0,
            "default_texts": [],
            "options": [
                {
                    "type": "string",
                    "name": "character",
                    "default": null,
                    "choices": [
                        "hutao",
                        "keqing",
                        "klee",
                        "nilou",
                        "yae_miko",
                        "zhongli"
                    ],
                    "description": "角色名",
                    "parser_flags": {
                        "short": true,
                        "long": true,
                        "short_aliases": [],
                        "long_aliases": []
                    }
                }
            ]
        },
        "keywords": [
            "原神吃"
        ],
        "shortcuts": [
            {
                "pattern": "胡桃吃",
                "humanized": null,
                "names": [],
                "texts": [],
                "options": {
                    "character": "hutao"
                }
            },
            {
                "pattern": "刻晴吃",
                "humanized": null,
                "names": [],
                "texts": [],
                "options": {
                    "character": "keqing"
                }
            },
            {
                "pattern": "可莉吃",
                "humanized": null,
                "names": [],
                "texts": [],
                "options": {
                    "character": "klee"
                }
            },
            {
                "pattern": "妮露吃",
                "humanized": null,
                "names": [],
                "texts": [],
                "options": {
                    "character": "nilou"
                }
            },
            {
                "pattern": "(?:八重神子|神子|八重)吃",
                "humanized": "八重神子吃",
                "names": [],
                "texts": [],
                "options": {
                    "character": "yae_miko"
                }
            },
            {
                "pattern": "钟离吃",
                "humanized": null,
                "names": [],
                "texts": [],
                "options": {
                    "character": "zhongli"
                }
            }
        ],
        "tags": [
            "刻晴",
            "胡桃",
            "钟离",
            "可莉",
            "妮露",
            "米哈游",
            "原神",
            "八重神子"
        ],
        "date_created": "2024-08-06T00:00:00+08:00",
        "date_modified": "2024-08-10T00:00:00+08:00"
    },
    {
        "key": "look_flat",
        "params": {
            "min_images": 1,
            "max_images": 1,
            "min_texts": 0,
            "max_texts": 1,
            "default_texts": [
                "可恶...被人看扁了"
            ],
            "options": [
                {
                    "type": "float",
                    "name": "ratio",
                    "default": 2.0,
                    "minimum": 1.0,
                    "maximum": 10.0,
                    "description": "图片“压扁”比例",
                    "parser_flags": {
                        "short": true,
                        "long": true,
                        "short_aliases": [],
                        "long_aliases": []
                    }
                }
            ]
        },
        "keywords": [
            "看扁"
        ],
        "shortcuts": [],
        "tags": [],
        "date_created": "2022-10-06T00:00:00+08:00",
        "date_modified": "2023-02-14T00:00:00+08:00"
    }
]
```
</details>

### 搜索表情

> /meme/search

**请求方式：** GET

**URL参数：**

| 参数名       | 类型 | 内容             | 是否必要 | 备注 |
| ------------ | ---- | ---------------- | -------- | ---- |
| query        | str  | 关键词           | 是       |      |
| include_tags | bool | 是否搜索表情标签 | 否       |      |

**json回复：** list(str)

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/search?query=%E7%B1%B3&include_tags=true'
```
响应示例：

```json
["bronya_holdsign","captain","firefly_holdsign","genshin_eat","hutao_bite","klee_eat","lost_dog","mihoyo","nahida_bite","painter"]
```
</details>

### 渲染表情列表图片

> /meme/tools/render_list

**请求方式：** POST

**表单参数：**

| 参数名            | 类型                        | 内容                 | 是否必要 | 备注                                                                                                                                                                                                             |
| ----------------- | --------------------------- | -------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| meme_properties   | dict(str, `MemeProperties`) | 表情属性             | 否       |                                                                                                                                                                                                                  |
| exclude_memes     | list(str)                   | 排除的表情           | 否       |                                                                                                                                                                                                                  |
| sort_by           | str                         | 排序方式             | 否       | 可选项：`key`（按表情名排序）、`keywords`（按表情关键词排序）、`keywords_pinyin`（按表情关键词拼音排序）、`date_created`（按表情创建时间排序）、`date_modified`（按表情修改时间排序），默认值：`keywords_pinyin` |
| sort_reverse      | bool                        | 是否倒序             | 否       |                                                                                                                                                                                                                  |
| text_template     | str                         | 表情显示文字模板     | 否       | 可用变量："{index}"（序号）、"{key}"（表情名）、"{keywords}"（关键词）、"{shortcuts}"（快捷指令）、"{tags}"（标签），默认值："{index}. {keywords}"                                                               |
| add_category_icon | bool                        | 是否添加表情分类图标 | 否       | 最大图片数目为 0 时分类为“图片表情包”，否则为“文字表情包”                                                                                                                                                        |

`MemeProperties` 对象：

| 字段     | 类型 | 内容     | 备注 |
| -------- | ---- | -------- | ---- |
| disabled | bool | 是否禁用 |      |
| hot      | bool | 是否热门 |      |
| new      | bool | 是否最新 |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/render_list' -d '{}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/02/01/Is5en9owSt4juVM.png)
</details>

### 渲染表情统计图片

> /meme/tools/render_statistics

**请求方式：** POST

**表单参数：**

| 参数名          | 类型         | 内容     | 是否必要 | 备注                                                           |
| --------------- | ------------ | -------- | -------- | -------------------------------------------------------------- |
| title           | str          | 标题     | 是       |                                                                |
| statistics_type | str          | 统计类型 | 是       | 可选项：`meme_count`（按表情统计）、`time_count`（按时间统计） |
| data            | list(`Data`) | 统计数据 | 是       |                                                                |

`Data` 为包含统计项与统计数值的列表，如：`["petpet", 10]`

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/render_statistics' -d '{"title":"表情调用统计","statistics_type":"meme_count","data":[["petpet",10],["crawl",5],["throw",1]]}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/02/01/GtnIRJWZaHgwV8E.png)
</details>

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/render_statistics' -d '{"title":"表情调用统计","statistics_type":"time_count","data":[["01/10",5],["01/11",10],["01/12",7],["01/13",3],["01/14",6],["01/15",10],["01/16",8]]}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/02/01/aqRb8xUnzIWOJeA.png)
</details>

### 获取表情信息

> /memes/:key/info

**请求方式：** GET

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

**json回复：** `MemeInfo`

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/memes/petpet/info'
```

响应示例：

```json
{
    "key": "petpet",
    "params": {
        "min_images": 1,
        "max_images": 1,
        "min_texts": 0,
        "max_texts": 0,
        "default_texts": [],
        "options": [
            {
                "type": "boolean",
                "name": "circle",
                "default": false,
                "description": "是否将图片变为圆形",
                "parser_flags": {
                    "short": true,
                    "long": true,
                    "short_aliases": [
                        "圆"
                    ],
                    "long_aliases": []
                }
            }
        ]
    },
    "keywords": [
        "摸",
        "摸摸",
        "摸头",
        "rua"
    ],
    "shortcuts": [],
    "tags": [],
    "date_created": "2021-08-01T00:00:00+08:00",
    "date_modified": "2021-08-01T00:00:00+08:00"
}
```
</details>

### 获取表情预览

> /memes/:key/preview

**请求方式：** GET

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/memes/petpet/preview' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/02/01/eMONvtfT4A1g7Io.gif)
</details>

### 制作表情

> /memes/:key

**请求方式：** POST

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

**表单参数：**

| 参数名     | 类型           | 内容                     | 是否必要 | 备注 |
| ---------- | -------------- | ------------------------ | -------- | ---- |
| images     | list(`Image`)  | 图片列表                 | 是       |      |
| image_data | dict(str, str) | 图片文件 base64 数据字典 | 是       |      |
| texts      | list(str)      | 文本列表                 | 是       |      |
| options    | dict           | 表情选项                 | 是       |      |

`Image` 对象：

| 字段 | 类型 | 内容    | 备注                             |
| ---- | ---- | ------- | -------------------------------- |
| name | str  | 图片名  |                                  |
| id   | str  | 图片 id | 仅用于区分同一次请求中的不同图片 |

`image_data` 为图片 id 与图片文件 base64 数据对应的字典

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/memes/petpet' -d '{"images":[{"name":"test","id":"image1"}],"image_data":{"image1":"iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAACXBIWXMAAC4jAAAuIwF4pT92AAAADElEQVQImWNg+M8AAAICAQAuFKzOAAAAAElFTkSuQmCC"},"texts":[],"options":{}}' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/02/01/SFUevmPxBuRA5GD.gif)
</details>
