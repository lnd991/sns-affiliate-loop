---
layout: post
title: "工作文件和终端加密确认"
description: "为了即使笔记本电脑或USB内存丢失也不易被读取内容，按顺序核对终端整体和文件单位加密、恢复密钥保管、向客户端发送方式、加密无法防止的事项的步骤。"
category: business
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
translation_key: file-encryption-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
lang: zh-CN
permalink: /zh-cn/2026/12/12/file-encryption-checklist/
---

在居家办公或副业中，客户资料、发票、作业中的项目文档容易集中在一台笔记本电脑或USB内存中。为了在终端丢失或被盗时保护内容，需要加密，但这不能替代备份或共享前的确认。

### 1. 确认终端整体加密

Windows中“BitLocker”或“设备加密”，Mac中“FileVault”是加密整个磁盘的功能。请在设置画面中确认是否开启、加密是否完成。Microsoft建议开启BitLocker后务必备份恢复密钥。恢复密钥是48位数字，没有它可能无法访问驱动器。

### 2. 将恢复密钥和密码保存在终端外部

若只将恢复密钥放在加密终端内部，关键时刻无法取出。请掌握保存在Microsoft账户、职场或学校账户、打印的纸张、USB内存等的位置，并将副本记在密码管理工具中。请在需要前先尝试取出。

### 3. 分别使用文件单位加密

若通过邮件发送或放入外部媒体，请使用带密码的加密档案（7-Zip等）或加密容器（VeraCrypt等）。密码不要使用短单词，像文章一样的长密码容易记住且难以猜测。IPA建议混合大写・小写・数字・符号，至少10个字符，且不要重复使用。根据工具不同，文件名可能不会被隐藏，请确认是保护内容还是保护文件名。

### 4. 确认云端和USB内存

云端存储请不仅确认保存时的加密，还要确认共享链接的范围・权限・有效期。高度机密的文件请在上传前自行加密，可以减少共享设定错误时的损害。USB内存请使用加密类型或放入加密容器，不要连接所有者不明的媒体。IPA也提醒注意外部媒体的处理。

### 5. 向客户端发送时

请通过邮件或云端发送加密文件，并通过电话・聊天・SMS等另一渠道传递密码。基本请勿将文件和密码放在同一封邮件中。请核对收件人姓名・公司名・电子邮件地址，并为链接设定有效期。请请求对方确认是否已打开，并请求删除不必要的副本。处理客户信息的程序已整理于居家办公处理客户信息・个人信息时的确认手续中。

### 6. 加密无法防止的事项

加密是使断电终端或被盗磁盘不易被读取的机制。对于登录状态下的画面、恶意软件或按键记录器、弱密码、钓鱼无效。邮件已发送、临时文件、下载、同步文件夹、备份中可能残留明文副本。请不要只依赖加密，而要结合屏幕锁定、更新、多要素认证。

### 7. 处分・出售前

请备份必要数据，退出账户后，遵循制造商或OS的官方程序进行初始化・处分。即使已加密，也请勿直接出售，请执行删除数据的步骤。详细流程请参考居家办公信息的安全处理与共享解除。

## 小结

- 确认终端的BitLocker・FileVault是否开启，并将恢复密钥保存在终端外部
- 发送的文件请加密，密码请通过另一渠道传递
- 请确认云端共享范围和USB内存所有者
- 请列出加密无法防止的泄露路径
- 处分・出售请执行备份和初始化步骤

## 参考资料

- Microsoft「BitLocker 的概要」: [页面](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (确认日期: 2026-12-12)
- Microsoft「BitLocker 回復キーの検索」: [页面](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (确认日期: 2026-12-12)
- Apple「FileVault的概要」: [页面](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (确认日期: 2026-12-12)
- 独立行政法人信息处理推进机构「日常における情報セキュリティ対策」: [页面](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (确认日期: 2026-12-12)
- 个人信息保护委员会「テレワークに伴う個人情報漏えい事案に関する注意事項」: [页面](https://www.ppc.go.jp/news/careful_information/telework/) (确认日期: 2026-12-12)
