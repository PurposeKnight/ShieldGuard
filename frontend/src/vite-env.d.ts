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
  export const ArrowLeft: ComponentType<IconProps>;
  export const ArrowRight: ComponentType<IconProps>;
  export const Home: ComponentType<IconProps>;
  export const MailWarning: ComponentType<IconProps>;
  export const Search: ComponentType<IconProps>;
  export const Settings2: ComponentType<IconProps>;
  export const Smartphone: ComponentType<IconProps>;
  export const Sparkles: ComponentType<IconProps>;
  export const WalletCards: ComponentType<IconProps>;
}
