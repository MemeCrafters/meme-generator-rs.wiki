from io import BytesIO
from pathlib import Path
from typing import Any, Union

import filetype
from meme_generator import (
    BooleanOption,
    FloatOption,
    IntegerOption,
    Meme,
    StringOption,
    get_memes,
)
from PIL import Image
from PIL.Image import Resampling

memes = sorted(get_memes(), key=lambda meme: meme.key)

current_path = Path(__file__).parent
image_path = current_path / "images"
thumb_path = current_path / "thumbs"
md_path = current_path / "表情列表.md"

image_path.mkdir(exist_ok=True, parents=True)
thumb_path.mkdir(exist_ok=True, parents=True)


def generate_image(meme: Meme, options: dict[str, Any] = {}):
    name = meme_image_name(meme, options)
    for path in image_path.iterdir():
        if name == path.stem:
            return

    result = meme.generate_preview(options)
    if not isinstance(result, bytes):
        raise RuntimeError(f"Failed to generate image for {meme.key}: {result}")
    ext = filetype.guess_extension(result)
    filename = f"{name}.{ext}"
    with open(image_path / filename, "wb") as f:
        f.write(result)

    img = Image.open(BytesIO(result))
    thumb_max_width = 150
    if img.width > thumb_max_width:
        img = img.convert("RGB").resize(
            (thumb_max_width, int(img.height * thumb_max_width / img.width)),
            Resampling.LANCZOS,
        )
    result_resized = BytesIO()
    img.convert("RGB").save(result_resized, "jpeg")
    content_resized = result_resized.getvalue()
    filename_resized = f"{name}.jpg"
    with open(thumb_path / filename_resized, "wb") as f:
        f.write(content_resized)


def meme_image_name(meme: Meme, options: dict[str, Any] = {}) -> str:
    name = f"{meme.key}_{meme.info.date_modified.strftime('%y%m%d')}"
    if options:
        name += "_" + "_".join(f"{key}_{value}" for key, value in options.items())
    return name


def generate_preview_images():
    for meme in memes:
        generate_image(meme)

        for option in meme.info.params.options:
            if isinstance(option, BooleanOption):
                generate_image(meme, {option.name: True})
            elif isinstance(option, StringOption):
                if option.choices:
                    for value in option.choices:
                        generate_image(meme, {option.name: value})


def meme_doc(meme: Meme) -> str:
    info = meme.info
    keywords = "、".join([f"`{keyword}`" for keyword in info.keywords])
    shortcuts = "、".join(
        [f'"{shortcut.humanized or shortcut.pattern}"' for shortcut in info.shortcuts]
    )
    tags = "、".join([f'"{tag}"' for tag in sorted(info.tags)])

    params = info.params
    image_num = f"`{params.min_images}`"
    if info.params.max_images > params.min_images:
        image_num += f" ~ `{params.max_images}`"
    text_num = f"`{params.min_texts}`"
    if params.max_texts > params.min_texts:
        text_num += f" ~ `{params.max_texts}`"
    default_texts = f"{', '.join([f'`{text}`' for text in params.default_texts])}"

    def option_doc(
        option: Union[BooleanOption, StringOption, IntegerOption, FloatOption],
    ) -> str:
        if isinstance(option, BooleanOption):
            option_type = "boolean"
        elif isinstance(option, StringOption):
            option_type = "string"
        elif isinstance(option, IntegerOption):
            option_type = "integer"
        elif isinstance(option, FloatOption):
            option_type = "float"
        else:
            raise

        text = (
            f"    - `{option.name}`\n"
            f"        - 描述：{option.description}\n"
            f"        - 类型：`{option_type}`\n"
            f"        - 默认值：`{option.default}`"
        )

        if isinstance(option, (IntegerOption, FloatOption)):
            if minimum := option.minimum:
                text += f"\n        - 最小值：`{minimum}`"
            if maximum := option.maximum:
                text += f"\n        - 最大值：`{maximum}`"

        if isinstance(option, StringOption):
            if choices := option.choices:
                text += f"\n        - 可选值：{'、'.join([f'`{c}`' for c in choices])}"

        parser_flags = option.parser_flags
        short_aliases = parser_flags.short_aliases
        if parser_flags.short:
            short_aliases.insert(0, option.name[0])
        long_aliases = parser_flags.long_aliases
        if parser_flags.long:
            long_aliases.insert(0, option.name)
        flags = f"{'、'.join([f'`-{flag}`' for flag in short_aliases])}"
        if flags:
            flags += "、"
        flags += f"{'、'.join([f'`--{flag}`' for flag in long_aliases])}"
        text += f"\n        - 命令行选项：{flags}"

        return text

    options = "\n".join([option_doc(option) for option in params.options])

    def image_doc(meme: Meme, options: dict[str, Any] = {}) -> str:
        name = meme_image_name(meme, options)
        img_path = Path()
        tmb_path = Path()
        for path in image_path.iterdir():
            if name == path.stem:
                img_path = path.relative_to(current_path)
        for path in thumb_path.iterdir():
            if name == path.stem:
                tmb_path = path.relative_to(current_path)
        return f"[![]({tmb_path})]({img_path})"

    preview_image = image_doc(meme)

    for option in meme.info.params.options:
        if isinstance(option, BooleanOption):
            preview_image += (
                "\n\n"
                + f'> 选项：{{"{option.name}": True}}\n\n'
                + image_doc(meme, {option.name: True})
            )
        elif isinstance(option, StringOption):
            if option.choices:
                for value in option.choices:
                    preview_image += (
                        "\n\n"
                        + f'> 选项：{{"{option.name}": "{value}"}}\n\n'
                        + image_doc(meme, {option.name: value})
                    )

    return (
        f"## {meme.key}\n\n"
        + f"- 关键词：{keywords}\n"
        + (f"- 快捷指令：{shortcuts}\n" if shortcuts else "")
        + (f"- 标签：{tags}\n" if tags else "")
        + f"- 需要图片数目：{image_num}\n"
        + f"- 需要文字数目：{text_num}\n"
        + (f"- 默认文字：[{default_texts}]\n" if default_texts else "")
        + (f"- 其他选项：\n{options}\n" if options else "")
        + "- 预览：（点击图片查看原图）\n\n"
        + f"{preview_image}"
    )


def generate_toc():
    return "\n".join(
        f"{i}. [{meme.key} ({'/'.join(meme.info.keywords)})](#{meme.key})"
        for i, meme in enumerate(memes, start=1)
    )


def generate_doc():
    doc = "以下为内置表情的关键词、所需参数等信息及表情预览\n\n按照表情的 `key` 排列\n\n\n"
    doc += generate_toc() + "\n\n\n"
    doc += "\n\n".join(meme_doc(meme) for meme in memes) + "\n"
    with open(md_path, "w") as f:
        f.write(doc)


def main():
    generate_preview_images()
    generate_doc()


if __name__ == "__main__":
    main()
