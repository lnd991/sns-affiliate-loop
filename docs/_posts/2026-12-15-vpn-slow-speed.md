---
layout: post
title: "VPNの速度が出ないときに確認すること — 測り方から接続先・プロトコル・MTUの順に切り分ける"
description: "VPNの速度が出ないときに、測定条件をそろえ、VPNのオンとオフ、接続先、UDPとTCP、MTU、端末と回線の順で原因を切り分ける手順を整理します。"
category: network
translation_key: vpn-slow-speed
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52089.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

VPNをつなぐと遅く感じるのは、暗号化と、接続先を経由する分だけ通信の条件が増えるからです。いきなり暗号方式やMTUを変える前に、測り方をそろえ、VPNのオンとオフ、接続先、プロトコルとMTU、端末と回線の順に切り分けます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="VPNの速度が出ないときは測定条件、VPNの有無、接続先、設定と端末の順に確認する">
<defs><marker id="arr-vpn-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 条件をそろえる</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. VPNの有無</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 接続先</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 設定と端末</text>
</svg>
<figcaption>一度に変えるのは一つだけ。変更の前後を同じ方法で測ると、何が効いたかを判断できます。</figcaption>
</figure>

## まず測り方をそろえる

同じ端末・場所・時間帯で、VPNのオンとオフを同じサイト・同じ作業で比べます。測定中は大きなダウンロードを止め、数回測って幅を見ます。MbpsとMB/sは混ぜません。VPNを切っても遅い場合は回線やWi-Fi側の問題です。Microsoftも、Wi-Fiの干渉や障害物、常駐プログラム、回線の混雑が速度に影響すると説明しています。Wi-Fi側は[Wi-Fiの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/wifi-slow-speed/)で切り分けられます。

## VPNのオンとオフで差を見る

VPNをつなぐと遅く、切ると速いなら、原因はVPNの経路か設定にあります。どちらも遅ければ、VPN以前の回線・時間帯・端末を先に疑います。VPNは通信を暗号化して接続先へ送るため、通信はいったん接続先を経由します。契約しているサービスなら、別の接続先を選べるか、障害情報を確認します。会社のVPNは自分で接続先を変えず、管理者の案内に従います。

## プロトコルとMTUを確認する

UDPとTCPのどちらで動いているかも影響します。OpenVPNのマニュアルはUDP向けに最適化されているとし、TCPは不安定・混雑したネットワークで効率と堅牢性が劣ることがあると説明しています。WireGuardはTCPをトンネルせず、TCP over TCPの性能が悪いことを理由に挙げています。

MTU（一度に送れるパケットの最大サイズ）が合わないと、速度低下や、作業中に接続が固まる症状が出ます。OpenVPNのマニュアルはtun-mtuの既定を1500とし、MTUの問題は活発に使っているときに接続が止まる形で現れやすいと説明しています。mssfixやfragmentで調整できますが、値は回線によって違うため、変更前を記録して一度に一つだけ変えます。設定全体は[VPNの設定を見直す](/sns-affiliate-loop/2026/12/15/vpn-settings-review/)も参考にしてください。

## 端末と回線の状態を確認する

最後に端末側の負荷を見ます。拡張機能や常駐ソフト、空きディスク容量、マルウェアなどが速度に影響することがあり、Microsoftもこれらを遅さの要因として挙げています。PCを再起動し、可能なら有線LANで同じ作業を比べます。Wi-Fiと有線で差が大きければ電波側、どちらも遅ければ回線か端末側です。VPNにつながらない場合は、[VPNに接続できないときの確認](/sns-affiliate-loop/2026/12/15/vpn-connection-fails/)を先に読んでください。

## 症状から切り分ける

| 症状 | 疑う場所 | 次にすること |
| --- | --- | --- |
| VPNを切ると速い | VPNの経路・設定 | 接続先を変え、設定を一つずつ変える |
| 接続先を変えても遅い | 端末・回線 | 有線にする、常駐ソフトを止める |
| 時間帯で変わる | 回線・接続先の混雑 | 別の時間帯に測る |
| 作業中に止まる | MTU | 変更前の値を残し、mssfixを試す |

## まとめ

- VPNのオンとオフを同じ条件で測り、差を先に見る
- 差があれば接続先、UDPとTCP、MTUの順に確認する
- 差がなければ回線・Wi-Fi・端末を疑う
- 変更前の値を記録し、一度に一つだけ変える

この記事にはアフィリエイト広告を含みます。

## 参考資料

- WireGuard「WireGuard: fast, modern, secure VPN tunnel」: [ページ](https://www.wireguard.com/) (確認日: 2026-12-15)
- WireGuard「Known Limitations」: [ページ](https://www.wireguard.com/known-limitations/) (確認日: 2026-12-15)
- OpenVPN「OpenVPN 2.6 Manual」: [ページ](https://openvpn.net/community-resources/reference-manual-for-openvpn-2-6/) (確認日: 2026-12-15)
- Microsoft サポート「Why is my Internet connection so slow?」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (確認日: 2026-12-15)
