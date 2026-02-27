# 通过 API 方式调用

以下是简单的 Python 调用示例：

```python
import base64
import httpx


def main():
    with open("test.png", "rb") as f:
        base64_data = base64.b64encode(f.read()).decode()

    url = "http://127.0.0.1:2233/image/upload"
    payload = {"type": "data", "data": base64_data}
    resp = httpx.post(url, json=payload)
    image_id = resp.json()["image_id"]

    url = "http://127.0.0.1:2233/memes/petpet"
    payload = {
        "images": [{"name": "test", "id": image_id}],
        "texts": [],
        "options": {"circle": True},
    }
    resp = httpx.post(url, json=payload)
    image_id = resp.json()["image_id"]

    url = f"http://127.0.0.1:2233/image/{image_id}"
    resp = httpx.get(url)
    with open("result.gif", "wb") as f:
      f.write(resp.content)


if __name__ == "__main__":
    main()
```

更完整的使用方式可以参考 [nonebot-plugin-memes-api](https://github.com/MemeCrafters/nonebot-plugin-memes-api)

## API 文档

### 上传图片

> /image/upload

**请求方式：** POST

**表单参数：**

| 字段    | 类型 | 内容             | 备注                           |
| ------- | ---- | ---------------- | ------------------------------ |
| type    | str  | 数据类型         | 可选项："url"、"path"、"data"  |
| url     | str  | 图片链接         | 当 "type" 为 "url" 时必须传入  |
| headers | str  | HTTP 请求头      | 当 "type" 为 "url" 时可选传入  |
| path    | str  | 图片路径         | 当 "type" 为 "path" 时必须传入 |
| data    | str  | 图片 base64 数据 | 当 "type" 为 "data" 时必须传入 |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/image/upload' -d '{"type":"url","url":"https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png"}'
```

响应示例：

```json
{ "image_id": "68b43ce0b712c2d5e405b6ee06bccc6e" }
```

</details>

### 上传图片（multipart）

> /image/upload/multipart

**请求方式：** POST

**表单参数：**

| 字段 | 类型 | 内容     | 备注 |
| ---- | ---- | -------- | ---- |
| file | file | 图片文件 | 必填 |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST 'http://127.0.0.1:2233/image/upload/multipart' -F 'file=@./test.png'
```

响应示例：

```json
{ "image_id": "68b43ce0b712c2d5e405b6ee06bccc6e" }
```

</details>

### 获取图片

> /image/:image_id

**请求方式：** GET

**路径参数：**

| 参数名   | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/image/68b43ce0b712c2d5e405b6ee06bccc6e' -o test.png
```

响应示例：

![test.png](https://s2.loli.net/2023/03/26/4URd1BKj3ToycLl.png)

</details>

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

**URL 参数：**

| 参数名       | 类型 | 内容     | 是否必要 | 备注                                                                                                                                                                                                          |
| ------------ | ---- | -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| sort_by      | str  | 排序方式 | 否       | 可选项：`key`（按表情名排序）、`keywords`（按表情关键词排序）、`keywords_pinyin`（按表情关键词拼音排序）、`date_created`（按表情创建时间排序）、`date_modified`（按表情修改时间排序），默认值：`key` |
| sort_reverse | bool | 是否倒序 | 否       | 默认值：`false`                                                                                                                                                                                               |

**JSON 回复：** list(str)

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/meme/keys?sort_by=keywords_pinyin&sort_reverse=false'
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

**URL 参数：**

| 参数名       | 类型 | 内容     | 是否必要 | 备注                                                                                                                                                                                                          |
| ------------ | ---- | -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| sort_by      | str  | 排序方式 | 否       | 可选项：`key`（按表情名排序）、`keywords`（按表情关键词排序）、`keywords_pinyin`（按表情关键词拼音排序）、`date_created`（按表情创建时间排序）、`date_modified`（按表情修改时间排序），默认值：`key` |
| sort_reverse | bool | 是否倒序 | 否       | 默认值：`false`                                                                                                                                                                                               |

**JSON 回复：** list(`MemeInfo`)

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
curl 'http://127.0.0.1:2233/meme/infos?sort_by=keywords_pinyin&sort_reverse=false'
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

**JSON 回复：** list(str)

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

**JSON 回复：** `MemeInfo`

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

**请求方式：** GET / POST

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

**POST 表单参数：**

| 参数名  | 类型                | 内容     | 是否必要 | 备注 |
| ------- | ------------------- | -------- | -------- | ---- |
| options | dict(str, `object`) | 预览选项 | 否       | 同对应表情的 options |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl 'http://127.0.0.1:2233/memes/petpet/preview'
```

POST 请求示例：

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/memes/petpet/preview' -d '{"options":{"circle":true}}'
```

响应示例：

```json
{ "image_id": "6f51f88005e4fba46d78700b4ce050a4" }
```

</details>

### 制作表情

> /memes/:key

**请求方式：** POST

**路径参数：**

| 参数名 | 类型 | 内容   | 备注 |
| ------ | ---- | ------ | ---- |
| key    | str  | 表情名 |      |

**表单参数：**

| 参数名  | 类型          | 内容     | 是否必要 | 备注 |
| ------- | ------------- | -------- | -------- | ---- |
| images  | list(`Image`) | 图片列表 | 是       |      |
| texts   | list(str)     | 文本列表 | 是       |      |
| options | dict          | 表情选项 | 是       |      |

`Image` 对象：

| 字段 | 类型 | 内容    | 备注 |
| ---- | ---- | ------- | ---- |
| name | str  | 图片名  |      |
| id   | str  | 图片 id |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/memes/petpet' -d '{"images":[{"name":"test","id":"68b43ce0b712c2d5e405b6ee06bccc6e"}],"texts":[],"options":{}}'
```

响应示例：

```json
{ "image_id": "2c16c6ba0829e979091549735f21f67e" }
```

</details>

### 其他 API

<details>
<summary>渲染表情列表图片</summary>

> /tools/render_list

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

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/render_list' -d '{}'
```

响应示例：

```json
{ "image_id": "651f26c68599265bece616602bfaca47" }
```

</details>

</details>

<details>
<summary>渲染表情统计图片</summary>

> /tools/render_statistics

**请求方式：** POST

**表单参数：**

| 参数名          | 类型         | 内容     | 是否必要 | 备注                                                           |
| --------------- | ------------ | -------- | -------- | -------------------------------------------------------------- |
| title           | str          | 标题     | 是       |                                                                |
| statistics_type | str          | 统计类型 | 是       | 可选项：`meme_count`（按表情统计）、`time_count`（按时间统计） |
| data            | list(`Data`) | 统计数据 | 是       |                                                                |

`Data` 为包含统计项与统计数值的列表，如：`["petpet", 10]`

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/render_statistics' -d '{"title":"表情调用统计","statistics_type":"meme_count","data":[["petpet",10],["crawl",5],["throw",1]]}'
```

响应示例：

```json
{ "image_id": "9840b02b0af64db88feae3d11cca8fab" }
```

请求示例：

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/render_statistics' -d '{"title":"表情调用统计","statistics_type":"time_count","data":[["01/10",5],["01/11",10],["01/12",7],["01/13",3],["01/14",6],["01/15",10],["01/16",8]]}'
```

响应示例：

```json
{ "image_id": "f0a041dc91ad62cdea29bec5eaa0d85a" }
```

</details>

</details>

<details>
<summary>图片操作</summary>

### 查看图片信息

> /tools/image_operations/inspect

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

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
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/inspect' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e"}'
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

### 水平翻转

> /tools/image_operations/flip_horizontal

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/flip_horizontal' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e"}'
```

响应示例：

```json
{ "image_id": "346c4b0cf64ca0b2cae0ff454ae43fdd" }
```

</details>

### 竖直翻转

> /tools/image_operations/flip_vertical

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/flip_vertical' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e"}'
```

响应示例：

```json
{ "image_id": "76f45e6deb35019495299378accc28be" }
```

</details>

### 旋转

> /tools/image_operations/rotate

**请求方式：** POST

**表单参数：**

| 参数名   | 类型          | 内容     | 是否必要 | 备注 |
| -------- | ------------- | -------- | -------- | ---- |
| image_id | str           | 图片 id  | 是       |      |
| degrees  | float \| null | 旋转角度 | 否       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/rotate' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e","degrees":30}'
```

响应示例：

```json
{ "image_id": "0b9fb1b69ccb39238bd7df99c3460144" }
```

</details>

### 调整大小

> /tools/image_operations/resize

**请求方式：** POST

**表单参数：**

| 参数名   | 类型        | 内容     | 是否必要 | 备注 |
| -------- | ----------- | -------- | -------- | ---- |
| image_id | str         | 图片 id  | 是       |      |
| width    | num \| null | 图片宽度 | 否       |      |
| height   | num \| null | 图片高度 | 否       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/resize' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e","width":50,"height":50}'
```

响应示例：

```json
{ "image_id": "3b59801ff2c093e442818fa69f02a5f9" }
```

</details>

### 裁剪

> /tools/image_operations/crop

**请求方式：** POST

**表单参数：**

| 参数名   | 类型        | 内容    | 是否必要 | 备注 |
| -------- | ----------- | ------- | -------- | ---- |
| image_id | str         | 图片 id | 是       |      |
| left     | num \| null | 左边界  | 否       |      |
| top      | num \| null | 上边界  | 否       |      |
| right    | num \| null | 右边界  | 否       |      |
| bottom   | num \| null | 下边界  | 否       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/crop' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e","left":100,"top":100,"right":300,"bottom":300}'
```

响应示例：

```json
{ "image_id": "3b59801ff2c093e442818fa69f02a5f9" }
```

</details>

### 灰度化

> /tools/image_operations/grayscale

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/grayscale' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e"}'
```

响应示例：

```json
{ "image_id": "4f6111fd50f132609680dbb5f3f4202c" }
```

</details>

### 反色

> /tools/image_operations/invert

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/invert' -d '{"image_id":"68b43ce0b712c2d5e405b6ee06bccc6e"}'
```

响应示例：

```json
{ "image_id": "bab0418e48551ea4b5222f126efac3ea" }
```

</details>

### 水平拼接

> /tools/image_operations/merge_horizontal

**请求方式：** POST

**表单参数：**

| 参数名    | 类型      | 内容         | 是否必要 | 备注 |
| --------- | --------- | ------------ | -------- | ---- |
| image_ids | list(str) | 图片 id 列表 | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/merge_horizontal' -d '{"image_ids":["68b43ce0b712c2d5e405b6ee06bccc6e","68b43ce0b712c2d5e405b6ee06bccc6e"]}'
```

响应示例：

```json
{ "image_id": "9d07d307e6b5c058a4c317c1588ce9c3" }
```

</details>

### 竖直拼接

> /tools/image_operations/merge_vertical

**请求方式：** POST

**表单参数：**

| 参数名    | 类型      | 内容         | 是否必要 | 备注 |
| --------- | --------- | ------------ | -------- | ---- |
| image_ids | list(str) | 图片 id 列表 | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/merge_vertical' -d '{"image_ids":["68b43ce0b712c2d5e405b6ee06bccc6e","68b43ce0b712c2d5e405b6ee06bccc6e"]}'
```

响应示例：

```json
{ "image_id": "8fc9dcca421ccc6ad9a1e992a4694cae" }
```

</details>

### gif 分解

> /tools/image_operations/gif_split

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段      | 类型      | 内容         | 备注 |
| --------- | --------- | ------------ | ---- |
| image_ids | list(str) | 图片 id 列表 |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/gif_split' -d '{"image_id":"2c16c6ba0829e979091549735f21f67e"}'
```

响应示例：

```json
{
  "image_ids": [
    "e09762e9a71b7dd893115b3d480b3977",
    "a9f83fd38118318bc703f75dd514fe83",
    "25dc0e6ea3193fe9f23f8e9c9d73b40c",
    "a543bc142a592706931394251dd593e6",
    "f79600b742cc2f3c41264da0ae2f2cc8"
  ]
}
```

</details>

### gif 合成

> /tools/image_operations/gif_merge

**请求方式：** POST

**表单参数：**

| 参数名    | 类型          | 内容         | 是否必要 | 备注 |
| --------- | ------------- | ------------ | -------- | ---- |
| image_ids | list(str)     | 图片 id 列表 | 是       |      |
| duration  | float \| null | 图片帧间隔   | 否       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/gif_merge' -d '{"image_ids":["68b43ce0b712c2d5e405b6ee06bccc6e","bab0418e48551ea4b5222f126efac3ea"]}'
```

响应示例：

```json
{ "image_id": "c47548cf9db9b0c5b133fab5d564ef85" }
```

</details>

### gif 倒放

> /tools/image_operations/gif_reverse

**请求方式：** POST

**表单参数：**

| 参数名   | 类型 | 内容    | 是否必要 | 备注 |
| -------- | ---- | ------- | -------- | ---- |
| image_id | str  | 图片 id | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/gif_reverse' -d '{"image_id":"2c16c6ba0829e979091549735f21f67e"}'
```

响应示例：

```json
{ "image_id": "57f38a0a5dee7abe6a9c7316e38147e8" }
```

</details>

### gif 调整帧间隔

> /tools/image_operations/gif_change_duration

**请求方式：** POST

**表单参数：**

| 参数名   | 类型  | 内容       | 是否必要 | 备注 |
| -------- | ----- | ---------- | -------- | ---- |
| image_id | str   | 图片 id    | 是       |      |
| duration | float | 图片帧间隔 | 是       |      |

**JSON 回复：**

| 字段     | 类型 | 内容    | 备注 |
| -------- | ---- | ------- | ---- |
| image_id | str  | 图片 id |      |

<details>
<summary>请求示例：</summary>

```bash
curl -X POST -H "Content-Type: application/json" 'http://127.0.0.1:2233/tools/image_operations/gif_change_duration' -d '{"image_id":"2c16c6ba0829e979091549735f21f67e","duration":0.02}'
```

响应示例：

```json
{ "image_id": "0a8368aa2333d7d33dd2afc9369ea9fe" }
```

</details>

</details>
