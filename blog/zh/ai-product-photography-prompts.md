# 真正管用的 AI 商品摄影提示词（附实例）

[HedaAI Blog](README.md) · AI 工具 · 2026-08-29 · [官网原文](https://hedaai.com/zh/blog/ai-product-photography-prompts)

[English](../en/ai-product-photography-prompts.md) · **简体中文** · [Deutsch](../de/ai-product-photography-prompts.md) · [Español](../es/ai-product-photography-prompts.md) · [Français](../fr/ai-product-photography-prompts.md) · [Italiano](../it/ai-product-photography-prompts.md) · [Nederlands](../nl/ai-product-photography-prompts.md) · [Português](../pt/ai-product-photography-prompts.md)

> [HedaAI](https://hedaai.cn/) 现行价格为标准 12 张套图含文案 $1。符合条件的新用户最高可得 $2 赠金，实际金额以注册页面为准。自选套图按张数计费。

网上能找到的多数 **AI 商品摄影提示词**都是为艺术创作写的，不是为卖货写的。它们生成的是一个漂亮的、但并不完全等于你的东西——瓶盖形状略有出入、标签上冒出了不存在的文字、Logo 差了那么一点。对电商来说，这就是一张废图，再好看也没用。

本文给你一套五段式公式、12 条覆盖完整商品图集的可复制提示词，以及能阻止模型"重新设计"你商品的保真规则。

## 多数商品提示词失败的三个原因

1. **只描述了氛围，没描述镜头。** "精美商品图，专业，8k"没有告诉模型构图、背景和光线，于是它每次都自己猜，而且每次猜得都不一样。
2. **纯文本生成。** 模型没见过你的商品，就不可能复现它，只能生成一个*品类里典型*的商品。做情绪板可以，做商品页不行。
3. **没有保真约束。** 缺少明确指令时，模型会"顺手优化"细节：把 Logo 摆正、把标签整理干净、把边角改圆、把颜色调"好看"。每一项都是日后的客诉。

第 2 和第 3 个问题的解法是同一个：**基于你的照片来生成**，并明确说明哪些不能变。

## 五段式提示词公式

下面每一条提示词都由这五个槽位组成，一个都不要漏。

| 槽位 | 该写什么 | 示例 |
|---|---|---|
| 1. 主体 | 确切的商品、材质、颜色、表面处理 | "a matte black stainless steel water bottle with a bamboo lid" |
| 2. 镜头与构图 | 镜头类型、角度、裁切 | "straight-on product shot, centred, product fills 85% of the frame" |
| 3. 背景与承载面 | 商品所处的位置 | "pure white seamless background, no props" |
| 4. 光线 | 方向、柔硬、阴影 | "soft large softbox from the front-left, gentle contact shadow" |
| 5. 输出规格 | 比例、分辨率、风格 | "square 1:1, high resolution, sharp focus, commercial product photography" |

然后加上保真句：*"Reproduce the product exactly as in the reference image — do not change its shape, proportions, colour, logo, or any text on the label."*

## 12 条可直接复制的提示词（整套商品图）

把方括号部分替换成你的商品即可。每一条都要带上保真句。**提示词保留英文**——主流图像模型对英文指令的响应最稳定，直接复制粘贴即可。

**1. 白底主图**
> Straight-on product photo of [product] on a pure white seamless background, product centred and filling about 85% of the frame, soft even studio lighting with a subtle contact shadow, no props, no text, square 1:1, high resolution, commercial e-commerce photography.

**2. 四分之三主视觉角度**
> [Product] photographed at a 45-degree three-quarter angle on pure white, soft key light from the upper left with a gentle fill, crisp edges, slight reflection beneath, square 1:1, sharp focus throughout.

**3. 俯拍平铺**
> Overhead flat-lay of [product] on a light neutral surface, shot from directly above, even diffused daylight, minimal negative space around the product, square 1:1.

**4. 微距细节**
> Extreme close-up of the [material / seam / texture / control] of [product], shallow depth of field, soft directional light raking across the surface to reveal texture, neutral background, square 1:1.

**5. 手持尺寸对比**
> A hand holding [product] at natural scale against a plain light background, natural window light, realistic skin tones, focus on the product, no jewellery or nail polish, square 1:1.

**6. 场景图——居家**
> [Product] in use on a bright kitchen counter, morning window light, soft shadows, a few out-of-focus household items in the background, warm neutral palette, square 1:1, editorial lifestyle photography.

**7. 场景图——户外**
> [Product] resting on a wooden picnic table outdoors, late-afternoon golden light, shallow depth of field with a blurred park background, natural colours, square 1:1.

**8. 模特上身/使用**
> A model using [product] in a bright minimal interior, natural pose, product clearly visible and in focus, soft daylight, neutral wardrobe that does not compete with the product, square 1:1.

**9. 信息图底板**
> [Product] centred on a clean light grey gradient background with generous empty space on the right side for feature callouts, even lighting, no text, square 1:1.

**10. 包装清单**
> [Product] with all included accessories arranged neatly in a grid on a pure white background, top-down view, even lighting, consistent spacing, square 1:1.

**11. 颜色款式**
> Five units of [product] in [colours] arranged in a row on pure white, identical angle and lighting for each, even spacing, square 1:1.

**12. 节日主视觉**
> [Product] styled for [season/holiday] with restrained props in a [palette] colour scheme, soft directional light, product remains the clear focal point, square 1:1.

## 保住商品不走样的几条规则

提示词只是一半，下面这些规则比措辞更重要：

- **永远基于真实照片生成。** 一张像样的参考图，胜过一百个形容词。
- **写清商业层面的禁止项。** "不要改 Logo、不要编造或翻译包装上的文字、不要改变比例和颜色。"
- **要修，不要重出。** 只有一处细节不对时，就局部修那一处——整张重出等于把你已经认可的一切重新掷一次骰子。
- **把标签放到 100% 检查。** 包装上凭空生成的文字，是最常见也最致命的 AI 破绽。
- **盯紧手部和反光。** 手持镜头和高光表面是模型至今仍容易翻车的地方，上架前务必逐张看。
- **保留一道保真检查。** 上架前把成图与原始照片并排比对一遍。

## 平台合规清单

图片是模型生成的，并不意味着可以豁免合规：

- 主图：纯白背景、只有商品、**无文字无水印**
- 图片必须反映**真实商品**——不得虚构功能或配件
- 若图中写实人物**完全由 AI 生成**，亚马逊要求上传前把 `contains-synthetic-performer` 关键词写入文件元数据。我们做了一个[免费浏览器工具](https://hedaai.cn/free-tools/amazon-ai-picture-mark)，可批量打标并逐张校验。
- 按平台核对尺寸与格式——见[全平台商品图片尺寸对照表](product-image-sizes-by-marketplace.md)

## 什么时候根本不该写提示词

写提示词是值得掌握的技能，但它只是手段，不是目的。一套完整商品图需要 8 张风格统一、各自合规、并且一眼能认出是同一件商品的图——那就是 8 条提示词、每条反复调几轮，再加上裁切和质检。

[HedaAI](https://hedaai.cn/) 直接省掉这个循环。上传一张或多张真实照片，它会规划并生成整套图——12 张图（8 张主图与画廊展示图加 4 张 A+ 横幅）以及商品文案——并把商品保真作为硬约束来执行，而不是写在提示词里祈祷。不用写提示词，不用反复抽卡。新账号赠送 最高 $2 免费额度（约可免费生成 2 个商品），之后每个商品 $1.00；首次生成为带水印预览，首次付款后自动去除水印并解锁 2K 高清下载。

想了解底层原理，可读 [AI 商品摄影是怎么工作的](how-ai-product-photography-works.md)；想横向对比，可看[主流 AI 商品图生成工具对比](best-ai-product-image-generators.md)。

## 核心要点

好的商品提示词在五个地方足够具体——主体、镜头、背景、光线、输出——并且在一个地方足够"防守"：明确告诉模型不要改动你的商品。从真实照片出发，能局部修就别整张重出，上传前逐张检查标签。做到这些，AI 才会从"生成某个商品的漂亮图"变成"生成你商品的可用图"。

## Frequently asked questions

### 什么样的 AI 商品摄影提示词才算好？

包含五个部分：精确描述的商品、镜头类型与构图、背景与承载面、光线、输出规格。大多数无效提示词只写了一种氛围，把其余四项全交给了运气。

### AI 为什么会改动我的商品？

纯文本生成本质上是「编」出一个像那么回事的商品，而不是复现你的商品。要保住真实商品，必须用图像条件生成——让模型基于你的照片工作——并明确禁止它改动外形、颜色、Logo 与标签文字。

### AI 生成的商品图能用在亚马逊上吗？

可以，前提是图片真实反映实际商品并符合技术规范。如果图中出现完全由 AI 生成的写实人物，亚马逊要求你在上传前给文件写入 contains-synthetic-performer 关键词。

### 一个商品需要写多少条提示词？

一套完整的商品图大约 8 张，也就是 8 条提示词——主图、角度图、尺寸对比、细节、使用场景、信息图底板、颜色款式和一张场景主视觉。手写并反复调这 8 条才是最耗时的部分，所以能直接规划整套图的工具通常更快。

### 需要写负向提示词吗？

做商品图需要。最有价值的负向提示不是审美层面的，而是保真层面的：不要改 Logo、不要在包装上编造文字、不要改变比例、手持图不要多长手指、不要出现摄影师的倒影。
