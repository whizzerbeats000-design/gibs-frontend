const APPROVED_GIBS_IMAGES: Record<string, { width: number; height: number }> = {
  "/images/gibs-hero-branded.webp": { width: 1050, height: 750 },
  "/images/gibs-hq-architecture-edited-branded.webp": { width: 1484, height: 1060 },
  "/images/gibs-hq-guest-residence-branded.webp": { width: 1484, height: 1060 },
  "/images/gibs-hq-classroom-branded.webp": { width: 1484, height: 1060 },
  "/images/gibs-hq-reception-room-branded.webp": { width: 1485, height: 1059 },
  "/images/gibs-ibafo-architecture-branded.webp": { width: 1485, height: 1059 },
  "/images/gibs-ibafo-front-gate-branded.webp": { width: 1672, height: 941 },
  "/images/gibs-abuja-architecture-branded.webp": { width: 1448, height: 1086 },
  "/images/gibs-abuja-school-exterior-branded.webp": { width: 1448, height: 1086 },
  "/images/gibs-abuja-office-branded.webp": { width: 1448, height: 1086 },
  "/images/abuja-training-participants-auditorium.webp": { width: 1080, height: 720 },
  "/images/abuja-training-audience-session.webp": { width: 1080, height: 720 },
  "/images/executive-training-table-discussion.webp": { width: 1080, height: 720 },
  "/images/gibs-abuja-office-staff-december-2026.webp": { width: 810, height: 1080 },
  "/images/national-pension-commission-training-abuja-november-2026.webp": { width: 810, height: 1080 },
};

export function gibsResponsiveImage(src: string) {
  const dimensions = APPROVED_GIBS_IMAGES[src];
  if (!dimensions) return { src };

  return {
    src,
    srcSet: `${src.replace(/\.webp$/, "-640.webp")} 640w, ${src} ${dimensions.width}w`,
    width: dimensions.width,
    height: dimensions.height,
  };
}
