以下是简单的 python 调用示例：

```python
import base64
import httpx


def main():
    with open("test.png", "rb") as f:
        base64_data = base64.b64encode(f.read()).decode()

    payload = {
        "images": [{"name": "test", "id": "image1"}],
        "image_data": {"image1": {"type": data, "data": base64_data}},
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

**json 回复：** list(str)

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/keys'
```

响应示例：

```json
[
  "5000choyen",
  "abstinence",
  "ace_attorney_dialog",
  "acg_entrance",
  "add_chaos",
  "addiction",
  "alike",
  "alipay",
  "always",
  "always_like"
]
```

</details>

### 获取表情信息列表

> /meme/infos

**请求方式：** GET

**json 回复：** list(`MemeInfo`)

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
  "pattern": "(?P<name>S+)正在玩(?P<game>S+)",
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
            "short_aliases": ["圆"],
            "long_aliases": []
          }
        }
      ]
    },
    "keywords": ["摸", "摸摸", "摸头", "rua"],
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
    "keywords": ["原神吃"],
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
      "default_texts": ["可恶...被人看扁了"],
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
    "keywords": ["看扁"],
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

**URL 参数：**

| 参数名       | 类型 | 内容             | 是否必要 | 备注 |
| ------------ | ---- | ---------------- | -------- | ---- |
| query        | str  | 关键词           | 是       |      |
| include_tags | bool | 是否搜索表情标签 | 否       |      |

**json 回复：** list(str)

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/search?query=%E7%B1%B3&include_tags=true'
```

响应示例：

```json
[
  "bronya_holdsign",
  "captain",
  "firefly_holdsign",
  "genshin_eat",
  "hutao_bite",
  "klee_eat",
  "lost_dog",
  "mihoyo",
  "nahida_bite",
  "painter"
]
```

</details>

### 获取表情信息

> /memes/:key/info

**请求方式：** GET

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

**json 回复：** `MemeInfo`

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
          "short_aliases": ["圆"],
          "long_aliases": []
        }
      }
    ]
  },
  "keywords": ["摸", "摸摸", "摸头", "rua"],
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

| 参数名     | 类型                   | 内容         | 是否必要 | 备注 |
| ---------- | ---------------------- | ------------ | -------- | ---- |
| images     | list(`Image`)          | 图片列表     | 是       |      |
| image_data | dict(str, `ImageData`) | 图片数据字典 | 是       |      |
| texts      | list(str)              | 文本列表     | 是       |      |
| options    | dict                   | 表情选项     | 是       |      |

`Image` 对象：

| 字段 | 类型 | 内容    | 备注                             |
| ---- | ---- | ------- | -------------------------------- |
| name | str  | 图片名  |                                  |
| id   | str  | 图片 id | 仅用于区分同一次请求中的不同图片 |

`ImageData` 对象：

| 字段    | 类型 | 内容             | 备注                           |
| ------- | ---- | ---------------- | ------------------------------ |
| type    | str  | 数据类型         | 可选项："url"、"path"、"data"  |
| url     | str  | 图片链接         | 当 "type" 为 "url" 时必须传入  |
| headers | str  | HTTP 请求头      | 当 "type" 为 "url" 时可选传入  |
| path    | str  | 图片路径         | 当 "type" 为 "path" 时必须传入 |
| data    | str  | 图片 base64 数据 | 当 "type" 为 "data" 时必须传入 |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/memes/petpet' -d '{"images":[{"name":"test","id":"image1"}],"image_data":{"image1":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}},"texts":[],"options":{}}' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/02/22/85Rqmrdexfy1vkX.gif)

</details>

### 其他 API

<details>
<summary>渲染表情列表图片</summary>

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

</details>

<details>
<summary>渲染表情统计图片</summary>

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

</details>

<details>
<summary>图片操作</summary>

##### 查看图片信息

> /meme/tools/image_operations/inspect

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

**json 回复：** `ImageInfo`

`ImageInfo` 对象：

| 字段             | 类型          | 内容           | 备注 |
| ---------------- | ------------- | -------------- | ---- |
| width            | num           | 图片宽度       |      |
| height           | num           | 图片高度       |      |
| is_multi_frame   | bool          | 是否动图       |      |
| frame_count      | num \| null   | 动图帧数       |      |
| average_duration | float \| null | 动图平均帧间隔 |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/inspect' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}}'
```

响应示例：

```json
{
  "width": 512,
  "height": 511,
  "is_multi_frame": false,
  "frame_count": null,
  "average_duration": null
}
```

</details>

##### 水平翻转

> /meme/tools/image_operations/flip_horizontal

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/flip_horizontal' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/dhxXDeNvAH15brl.png)

</details>

##### 竖直翻转

> /meme/tools/image_operations/flip_vertical

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/flip_vertical' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/DLHIhFBin5NCGQl.png)

</details>

##### 旋转

> /meme/tools/image_operations/rotate

**请求方式：** POST

**表单参数：**

| 参数名  | 类型          | 内容     | 是否必要 | 备注 |
| ------- | ------------- | -------- | -------- | ---- |
| image   | `ImageData`   | 图片数据 | 是       |      |
| degrees | float \| null | 旋转角度 | 否       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/rotate' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},"degrees":30}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/k69MKIteBZoQbuD.png)

</details>

##### 调整大小

> /meme/tools/image_operations/resize

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |
| width  | num \| null | 图片宽度 | 否       |      |
| height | num \| null | 图片高度 | 否       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/resize' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},"width":50,"height":50}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/wdZ5fIN1V92KM73.png)

</details>

##### 裁剪

> /meme/tools/image_operations/crop

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |
| left   | num \| null | 左边界   | 否       |      |
| top    | num \| null | 上边界   | 否       |      |
| right  | num \| null | 右边界   | 否       |      |
| bottom | num \| null | 下边界   | 否       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/crop' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},"left":100,"top":100,"right":300,"bottom":300}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/UOr7fVx6A5gqmCD.png)

</details>

##### 灰度化

> /meme/tools/image_operations/grayscale

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/grayscale' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/XO5sG7ctIiuAe9N.png)

</details>

##### 反色

> /meme/tools/image_operations/invert

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/invert' -d '{"image":{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/8xgpCW9VmAEy6YI.png)

</details>

##### 水平拼接

> /meme/tools/image_operations/merge_horizontal

**请求方式：** POST

**表单参数：**

| 参数名 | 类型               | 内容     | 是否必要 | 备注 |
| ------ | ------------------ | -------- | -------- | ---- |
| images | list(`ImageData`） | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/merge_horizontal' -d '{"images":[{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}]}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/ahOYkWsXLDARug8.png)

</details>

##### 竖直拼接

> /meme/tools/image_operations/merge_vertical

**请求方式：** POST

**表单参数：**

| 参数名 | 类型               | 内容     | 是否必要 | 备注 |
| ------ | ------------------ | -------- | -------- | ---- |
| images | list(`ImageData`） | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/merge_vertical' -d '{"images":[{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}]}' -o result.png
```

响应示例：

![result.png](https://s2.loli.net/2025/03/09/PFDtMGlkIJs3Wz4.png)

</details>

##### gif 分解

> /meme/tools/image_operations/gif_split

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

**json 回复：**

多张图片的 base64 字符串列表

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/gif_split' -d '{"image":{"type":"url","url":"https://s2.loli.net/2025/02/22/85Rqmrdexfy1vkX.gif"}}'
```

响应示例：

```json
[
  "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"
]
```

</details>

##### gif 合成

> /meme/tools/image_operations/gif_merge

**请求方式：** POST

**表单参数：**

| 参数名   | 类型              | 内容       | 是否必要 | 备注 |
| -------- | ----------------- | ---------- | -------- | ---- |
| images   | list(`ImageData`) | 图片数据   | 是       |      |
| duration | float \| null     | 图片帧间隔 | 否       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/gif_merge' -d '{"images":[{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"},{"type":"url","url":"https://s2.loli.net/2025/03/09/8xgpCW9VmAEy6YI.png"}]}' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/03/09/M68j54kOxcmGWbu.gif)

</details>

##### gif 倒放

> /meme/tools/image_operations/gif_reverse

**请求方式：** POST

**表单参数：**

| 参数名 | 类型        | 内容     | 是否必要 | 备注 |
| ------ | ----------- | -------- | -------- | ---- |
| image  | `ImageData` | 图片数据 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/gif_reverse' -d '{"image":{"type":"url","url":"https://s2.loli.net/2025/03/09/4EI1UkQHq6iBVDv.gif"}}' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/03/09/Db1Oc8CjUloRq9t.gif)

</details>

##### gif 调整帧间隔

> /meme/tools/image_operations/gif_change_duration

**请求方式：** POST

**表单参数：**

| 参数名   | 类型        | 内容       | 是否必要 | 备注 |
| -------- | ----------- | ---------- | -------- | ---- |
| image    | `ImageData` | 图片数据   | 是       |      |
| duration | float       | 图片帧间隔 | 是       |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/meme/tools/image_operations/gif_change_duration' -d '{"image":{"type":"url","url":"https://s2.loli.net/2025/02/22/85Rqmrdexfy1vkX.gif"},"duration":0.02}' -o result.gif
```

响应示例：

![result.gif](https://s2.loli.net/2025/03/09/MT3zofsh9abpZkR.gif)

</details>

</details>
