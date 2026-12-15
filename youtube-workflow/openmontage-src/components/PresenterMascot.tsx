import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

// Deterministic presenter mascot: bobs, blinks, and "talks" (mouth opens and
// closes) based only on the local frame inside its Sequence, so renders are
// seek-safe and reproducible. A speech bubble shows the current point label.

interface PresenterMascotProps {
  label?: string;
  accentColor?: string;
  position?: string;
  /** Per-video-frame audio loudness envelope (0-1) for pseudo lip-sync. */
  envelope?: number[];
  /** Global video frame at which this overlay's Sequence starts. */
  startFrame?: number;
  scale?: number;
}

export const PresenterMascot: React.FC<PresenterMascotProps> = ({
  label,
  accentColor = "#22D3EE",
  position = "bottom-left",
  envelope,
  startFrame = 0,
  scale = 1,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const entrance = spring({ frame, fps, config: { damping: 14, stiffness: 90 } });
  const envIdx = Math.min(startFrame + frame, (envelope?.length ?? 1) - 1);
  const env = envelope ? envelope[Math.max(0, envIdx)] ?? 0 : Math.abs(Math.sin(frame * 0.45));
  const bob = Math.sin(frame * 0.06) * 6 + env * 3;
  const tilt = Math.sin(frame * 0.04) * 2;
  const blink = frame % 130 < 7 ? 0.15 : 1;
  const mouthOpen = 2 + env * 16;
  const waveArm = 10 * Math.sin(frame * 0.12);

  const ink = "#0F172A";

  return (
    <div
      style={{
        position: "absolute",
        bottom: position === "bottom-right" ? 36 : 36,
        left: position === "bottom-right" ? undefined : 40,
        right: position === "bottom-right" ? 40 : undefined,
        width: 330,
        transform: `translateY(${bob}px) scale(${(0.6 + 0.4 * entrance) * scale}) rotate(${tilt}deg)`,
        transformOrigin: "bottom center",
        pointerEvents: "none",
      }}
    >
      {label ? (
        <div
          style={{
            position: "relative",
            background: "#F8FAFC",
            color: ink,
            borderRadius: 18,
            padding: "12px 18px",
            fontSize: 21,
            fontWeight: 700,
            lineHeight: 1.35,
            textAlign: "center",
            boxShadow: "0 10px 30px rgba(0,0,0,0.35)",
            marginBottom: 14,
            marginLeft: 30,
          }}
        >
          {label}
          <div
            style={{
              position: "absolute",
              bottom: -8,
              left: 90,
              width: 18,
              height: 18,
              background: "#F8FAFC",
              transform: "rotate(45deg)",
            }}
          />
        </div>
      ) : null}
      <svg viewBox="0 0 300 300" width="300" height="300" style={{ display: "block", margin: "0 auto" }}>
        {/* shadow */}
        <ellipse cx="150" cy="284" rx="82" ry="12" fill="rgba(0,0,0,0.35)" />
        {/* antenna */}
        <line x1="150" y1="38" x2="150" y2="64" stroke={ink} strokeWidth="7" strokeLinecap="round" />
        <circle cx="150" cy="30" r="13" fill={accentColor} stroke={ink} strokeWidth="6" />
        {/* ears */}
        <circle cx="66" cy="128" r="16" fill={accentColor} stroke={ink} strokeWidth="6" />
        <circle cx="234" cy="128" r="16" fill={accentColor} stroke={ink} strokeWidth="6" />
        {/* head */}
        <rect x="70" y="60" width="160" height="130" rx="42" fill="#F8FAFC" stroke={ink} strokeWidth="7" />
        {/* eyes */}
        <ellipse cx="118" cy="118" rx="11" ry={14 * blink} fill={ink} />
        <ellipse cx="182" cy="118" rx="11" ry={14 * blink} fill={ink} />
        <circle cx="122" cy="112" r="3.5" fill="#FFFFFF" />
        <circle cx="186" cy="112" r="3.5" fill="#FFFFFF" />
        {/* cheeks */}
        <circle cx="96" cy="146" r="10" fill={accentColor} opacity="0.55" />
        <circle cx="204" cy="146" r="10" fill={accentColor} opacity="0.55" />
        {/* talking mouth */}
        <ellipse cx="150" cy="152" rx="17" ry={mouthOpen + 3} fill={ink} />
        {/* body */}
        <path d="M105 195 L195 195 L212 268 Q150 284 88 268 Z" fill={accentColor} stroke={ink} strokeWidth="7" strokeLinejoin="round" />
        {/* chest light */}
        <circle cx="150" cy="232" r="13" fill="#F8FAFC" stroke={ink} strokeWidth="5" />
        {/* waving arm (left) */}
        <g transform={`rotate(${-18 + waveArm} 98 208)`}>
          <line x1="98" y1="208" x2="58" y2="172" stroke={ink} strokeWidth="13" strokeLinecap="round" />
          <line x1="98" y1="208" x2="58" y2="172" stroke={accentColor} strokeWidth="7" strokeLinecap="round" />
          <circle cx="56" cy="170" r="11" fill="#F8FAFC" stroke={ink} strokeWidth="5" />
        </g>
        {/* pointer arm (right) */}
        <g transform={`rotate(${-24 + 6 * Math.sin(frame * 0.08)} 202 208)`}>
          <line x1="202" y1="208" x2="246" y2="176" stroke={ink} strokeWidth="13" strokeLinecap="round" />
          <line x1="202" y1="208" x2="246" y2="176" stroke={accentColor} strokeWidth="7" strokeLinecap="round" />
          <line x1="246" y1="176" x2="278" y2="122" stroke="#F59E0B" strokeWidth="7" strokeLinecap="round" />
          <circle cx="280" cy="118" r="9" fill="#F59E0B" stroke={ink} strokeWidth="5" />
        </g>
      </svg>
    </div>
  );
};
