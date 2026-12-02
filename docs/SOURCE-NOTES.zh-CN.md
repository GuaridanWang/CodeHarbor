# 源码出处与版本一致性

此仓库从用户已创建的私人插件 **`zh-songcraft-strict` 1.0.0** 导出，保留原始技能指令、参考要求、审计脚本、模板和测试，并补充双语说明、CI 与使用指南。

`skills/lyric-composer-strict/skill-manifest.json` 是此前单独封装 Skill 时写下的兼容元数据。其中 `installation_status: packaged-not-installed` 是**当时打包阶段的历史标记**，并不表示账户现在仍未安装；当前账户安装状态需从插件界面查询。这个字段不是 `plugin.json` 规范要求的安装状态字段，不由 GitHub 反映。

仓库发布到 GitHub，与私人插件重新打包发布，是两个互不自动同步的过程。维护者修改仓库源码后，如果需要让账户里的插件应用修改，还需要通过插件的更新/发行流程单独发布版本。
