# 参与贡献

这份路线来自真实的学习和交付过程，欢迎一起完善。

## 可以贡献什么

| 想做的事 | 怎么做 |
| --- | --- |
| 推荐某一课更好的资源 | [推荐学习资源](https://github.com/kevingithub/fde-roadmap/issues/new?template=resource.yml) |
| 补充一份 FDE 岗位 JD | [补充 JD](https://github.com/kevingithub/fde-roadmap/issues/new?template=jd.yml) |
| 分享面经 | [分享面经](https://github.com/kevingithub/fde-roadmap/issues/new?template=interview-experience.yml) |
| 分享你做完的项目或交付案例 | [分享案例](https://github.com/kevingithub/fde-roadmap/issues/new?template=case-study.yml) |
| 指出错误或过时内容 | [内容勘误](https://github.com/kevingithub/fde-roadmap/issues/new?template=lesson-fix.yml) |
| 改代码模板、修 bug | 直接提 PR |

## 几条规则

1. **链接要能打开**。优先官方文档和一手资料，少用转载。
2. **用自己的话写**，不整段复制别人的文章、书或招聘原文。
3. **数字要有出处**。案例里的数字必须真实，没有就写「待测」。
4. **不放任何密钥和个人信息**。示例数据用虚构的，并且注明是虚构的。
5. **非官方**：本仓库和任何招聘方、平台方都没有关系，写内容时不要暗示官方背书。

## 代码模板的要求

- 不配置任何密钥也能跑（提供 `--mock` 或 `--dry-run`）。
- 配测试，`python -m pytest templates -q` 全部通过。
- 密钥只从环境变量读取。

## 许可

提交到本仓库的文档按 CC BY-SA 4.0 授权，代码按 MIT 授权，见 [LICENSE](LICENSE) 和 [LICENSE-CODE](LICENSE-CODE)。
