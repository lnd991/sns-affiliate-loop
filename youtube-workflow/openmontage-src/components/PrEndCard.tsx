import { Img, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { resolveAsset } from "../lib/resolveAsset";

// Creator-produced PR end card: clear advertising disclosure, the article URL
// as scannable QR code + readable text. Deterministic entrance animation only.

interface PrEndCardProps {
  title?: string;
  subtitle?: string;
  url?: string;
  qrImage?: string;
  disclosure?: string;
  accentColor?: string;
  textColor?: string;
}

export const PrEndCard: React.FC<PrEndCardProps> = ({
  title = "ブログ記事で詳しく解説",
  subtitle,
  url,
  qrImage,
  disclosure = "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。",
  accentColor = "#22D3EE",
  textColor = "#F8FAFC",
}) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const vertical = width < 1400;
  const entrance = spring({ frame, fps, config: { damping: 16, stiffness: 80 } });
  const opacity = interpolate(frame, [0, 14], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const slideY = interpolate(frame, [0, 18], [36, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  // Secondary text follows the theme text color (dark on light themes,
  // light on dark themes) instead of assuming a dark backdrop.
  const withAlpha = (hex: string, alpha: number): string => {
    const m = /^#([0-9a-fA-F]{6})$/.exec(hex.trim());
    if (!m) return hex;
    const n = parseInt(m[1], 16);
    return `rgba(${(n >> 16) & 255}, ${(n >> 8) & 255}, ${n & 255}, ${alpha})`;
  };

  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        padding: vertical ? "150px 56px 190px" : "80px 96px 60px",
        display: "flex",
        flexDirection: "column",
        opacity,
        transform: `translateY(${slideY}px) scale(${0.97 + 0.03 * entrance})`,
      }}
    >
      <div style={{ display: "flex", flexDirection: vertical ? "column" : "row", gap: vertical ? 44 : 64, flex: 1, alignItems: "center", justifyContent: vertical ? "center" : "flex-start" }}>
        <div style={{ flex: 1 }}>
          <div
            style={{
              display: "inline-block",
              background: "#DC2626",
              color: "#FFFFFF",
              fontSize: 28,
              fontWeight: 800,
              letterSpacing: 3,
              padding: "10px 24px",
              borderRadius: 999,
            }}
          >
            PR・広告
          </div>
          <div
            style={{
              fontSize: vertical ? 54 : 66,
              fontWeight: 800,
              lineHeight: 1.25,
              color: textColor,
              marginTop: 28,
            }}
          >
            {title}
          </div>
          {subtitle ? (
            <div style={{ fontSize: 32, lineHeight: 1.45, color: withAlpha(textColor, 0.82), marginTop: 18 }}>
              {subtitle}
            </div>
          ) : null}
          {url ? (
            <div
              style={{
                marginTop: 36,
                background: "rgba(15,23,42,0.78)",
                border: `3px solid ${accentColor}`,
                borderRadius: 20,
                padding: "20px 26px",
              }}
            >
              <div style={{ fontSize: 22, fontWeight: 700, color: accentColor, letterSpacing: 2, marginBottom: 10 }}>
                記事URL
              </div>
              <div
                style={{
                  fontSize: 35,
                  fontWeight: 700,
                  lineHeight: 1.3,
                  color: accentColor,
                  wordBreak: "break-all",
                  fontFamily: "Consolas, monospace",
                }}
              >
                {url}
              </div>
            </div>
          ) : null}
          <div style={{ fontSize: 26, lineHeight: 1.4, color: withAlpha(textColor, 0.78), marginTop: 20 }}>
            QRコードを読み取るか、概要欄のリンクからアクセスできます
          </div>
        </div>
        {qrImage ? (
          <div
            style={{
              background: "#FFFFFF",
              borderRadius: 28,
              padding: 30,
              width: vertical ? 340 : 440,
              textAlign: "center",
              boxShadow: "0 18px 50px rgba(0,0,0,0.4)",
            }}
          >
            <Img src={resolveAsset(qrImage)} style={{ width: vertical ? 280 : 360, height: vertical ? 280 : 360, margin: "0 auto" }} />
            <div style={{ fontSize: 26, fontWeight: 700, color: "#0F172A", marginTop: 14 }}>
              スマホで読み取り
            </div>
          </div>
        ) : null}
      </div>
      <div style={{ fontSize: 24, lineHeight: 1.4, color: withAlpha(textColor, 0.85), marginTop: 24 }}>
        {disclosure}
      </div>
    </div>
  );
};
