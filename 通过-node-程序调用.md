# 通过 Node.js 程序调用

可以通过 Node.js 程序调用表情制作函数。

## 安装

```bash
pnpm add @memecrafters/meme-generator
# 或
npm i @memecrafters/meme-generator
```

要求：Node.js >= 20。

## 最小示例

```js
import { getMeme } from "@memecrafters/meme-generator";
import { readFileSync, writeFileSync } from "node:fs";

function unwrapResult(result) {
  if (result.type === "Ok") return result.field0;
  throw new Error(JSON.stringify(result.field0));
}

const meme = getMeme("petpet");
if (!meme) throw new Error("meme not found: petpet");

const avatar = readFileSync("./avatar.jpg");
const result = meme.generate(
  [{ name: "test", data: avatar }],
  [],
  {
    circle: { type: "Boolean", field0: true },
  }
);

const image = unwrapResult(result);
writeFileSync("./result.gif", image);
```

## 常用接口

```js
import {
  getVersion,
  getMemeKeys,
  getMemes,
  searchMemes,
  MemeSortBy,
} from "@memecrafters/meme-generator";

console.log(getVersion());
console.log(getMemeKeys(MemeSortBy.Key, false));
console.log(getMemes(MemeSortBy.DateModified, true).length);
console.log(searchMemes("摸", true));
```

## 预览图生成

```js
import { getMeme } from "@memecrafters/meme-generator";
import { writeFileSync } from "node:fs";

function unwrapResult(result) {
  if (result.type === "Ok") return result.field0;
  throw new Error(JSON.stringify(result.field0));
}

const meme = getMeme("petpet");
if (!meme) throw new Error("meme not found: petpet");

const preview = meme.generatePreview({
  circle: { type: "Boolean", field0: true },
});

writeFileSync("./preview.gif", unwrapResult(preview));
```

## 工具接口（Tools）

```js
import { Tools } from "@memecrafters/meme-generator";
import { readFileSync, writeFileSync } from "node:fs";

function unwrapResult(result) {
  if (result.type === "Ok") return result.field0;
  throw new Error(JSON.stringify(result.field0));
}

const image = readFileSync("./input.png");

const rotated = Tools.ImageOperations.rotate(image, { degrees: 30 });
writeFileSync("./rotated.png", unwrapResult(rotated));

const inspected = Tools.ImageOperations.inspect(image);
if (inspected.type === "Ok") {
  console.log(inspected.field0);
}
```

## 资源检查

```js
import { Resources } from "@memecrafters/meme-generator";

// 同步检查（阻塞）
Resources.checkResources();

// 后台检查（非阻塞）
Resources.checkResourcesInBackground();
```

更完整的使用方式可以参考项目中的 TypeScript 声明文件：
`meme_generator_node/index.d.ts`
