---
layout: post
title: "网站无法打开或加载缓慢时，DNS设定确认步骤"
description: "特定网站无法打开、更换Wi-Fi后无法连接、仅首次显示缓慢。此时应怀疑DNS，确认当前值记录、使用nslookup进行比较、清除缓存、临时更改DNS并还原的步骤。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
translation_key: dns-settings-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
lang: zh-CN
permalink: /zh-cn/2026/12/12/dns-settings-checklist/
---

网站无法打开或加载缓慢时，直接更改DNS并非最佳选择。DNS是将域名转换为IP地址的机制。请先判断原因是DNS、线路还是网站侧。

## 怀疑DNS的症状参考

- 仅一个网站无法打开：可能是该网站故障或缓存问题。若其他网站可打开，则怀疑网站侧。
- 所有网站均无法打开：可能是终端DNS、路由器或线路的问题。
- 仅更换Wi-Fi后立即出现：可能是各连接的DNS设定或VPN影响。
- 仅首次显示缓慢：可能是域名解析或缓存问题。
- 内容加载缓慢：也需怀疑线路或服务器。测量方法可参考家庭网络速度测试选购前确认。

## 确认当前DNS设定

Windows请在命令提示符执行 `ipconfig /all`，查看“DNS服务器”。也可在设置应用的“网络和Internet” > 适配器 > “DNS服务器分配”中确认，或使用PowerShell的 `Get-DnsClientServerAddress` 一览查看。

macOS为“系统设置” > “网络” > 服务 > “详细信息” > “DNS”。

请将数值连同截图一起记下。若手动设定、VPN或浏览器的“安全DNS”残留，可能会被覆盖。

## 路由器与OS，哪者优先？

终端手动指定的DNS通常优先于路由器分配的DNS。路由器设定会影响所有终端，VPN或浏览器的DoH（DNS over HTTPS）还可能进一步覆盖。请逐一变更并记录。路由器侧可参考变更路由器DNS设定前的确认清单。

## 使用nslookup比较

执行 `nslookup example.com` 向当前DNS查询，执行 `nslookup example.com 8.8.8.8` 与其他DNS比较。

- 两者相同：不一定是DNS原因。
- 仅当前失败：当前DNS或路径问题。
- 两者均失败：可能是域名或线路侧。
- 每次均缓慢：域名解析缓慢。

请记下错误信息（timed out、Nonexistent domain等）。

## 临时更改为公共DNS

排查时可尝试8.8.8.8或1.1.1.1。请记录原始值，仅在一台设备上尝试。若能打开，则很可能是DNS原因，但在继续使用前，请确认提供商的隐私政策以及对内部系统、邮件、VPN的影响，用完后请还原。

## 清除DNS缓存

Windows可使用 `ipconfig /flushdns` 清除，并使用 `ipconfig /displaydns` 确认。macOS在更改设定后重新连接网络或重启即可确认。

## 变更前需确认的事项

- 想修复什么
- 变更前的数值和还原方法
- 影响的终端范围
- 运营商推荐设定
- 对内部系统、邮件、VPN的影响

若没有目的仅凭“可能会变快”就更改，将无法追踪原因。

## 安全注意事项

DoH使用HTTPS加密查询，防止窃听。但若浏览器独自使用DoH，则可能看起来OS的DNS设定未生效。公共DNS会将查询的名称传递给提供商，请阅读提供商说明了解记录处理方式。不要轻易安装“DNS加速”工具也很重要。

## 可能是网站或运营商侧的故障

若仅一个网站，请查看该网站故障信息，并尝试使用共享网络等其他线路。若全部无法打开，请查看运营商故障信息，并仅重启路由器一次。与其反复初始化，不如将排查结果记下并咨询。

## 小结

- 根据症状判断是否为DNS
- 变更前记录当前数值
- 使用nslookup与其他DNS比较
- 临时变更后请还原
- 注意DoH或VPN覆盖

## 参考资料

- JPNIC「DNSとは」: [页面](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (确认日期: 2026-12-12)
- Apple「Mac的“DNS”设定变更方法」: [页面](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (确认日期: 2026-12-12)
- Microsoft「ipconfig」: [页面](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (确认日期: 2026-12-12)
- Microsoft「nslookup」: [页面](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (确认日期: 2026-12-12)
- Microsoft「Get-DnsClientServerAddress」: [页面](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (确认日期: 2026-12-12)
- Microsoft「在Windows Server 2022中通过HTTPS (DoH) 保护DNS客户端」: [页面](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (确认日期: 2026-12-12)
