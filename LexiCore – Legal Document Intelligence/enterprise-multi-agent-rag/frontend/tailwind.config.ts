import type { Config } from 'tailwindcss';
const config: Config = { content: ['./src/**/*.{js,ts,jsx,tsx,mdx}'], theme: { extend: { colors: { ink: '#172033', teal: '#0f766e', canvas: '#f5f7fa' } } }, plugins: [] };
export default config;
