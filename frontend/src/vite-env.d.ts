/// <reference types="vite/client" />
declare module 'lucide-react' {
  import type { ComponentType, SVGProps } from 'react';
  type IconProps = SVGProps<SVGSVGElement> & { size?: number | string };
  export const ShieldCheck: ComponentType<IconProps>;
  export const Link2: ComponentType<IconProps>;
  export const MessageSquareWarning: ComponentType<IconProps>;
  export const ReceiptText: ComponentType<IconProps>;
  export const Upload: ComponentType<IconProps>;
  export const AlertTriangle: ComponentType<IconProps>;
  export const CalendarClock: ComponentType<IconProps>;
  export const CheckCircle2: ComponentType<IconProps>;
  export const FileWarning: ComponentType<IconProps>;
  export const History: ComponentType<IconProps>;
}
