import { createMDX } from 'fumadocs-mdx/next';

const withMDX = createMDX();

/** @type {import('next').NextConfig} */
const config = {
  reactStrictMode: true,
  // Emits .next/standalone, which is what the container image runs.
  output: 'standalone',
  // Old URLs that search engines still crawl. Each one points to the page
  // that replaced it, with a 301 so the old address drops out of the index.
  async redirects() {
    return [
      {
        source: '/docs/getting-started/setup-wizard',
        destination: '/docs/getting-started/first-launch',
        statusCode: 301,
      },
      {
        source: '/pt-BR/docs/getting-started/setup-wizard',
        destination: '/pt-BR/docs/getting-started/first-launch',
        statusCode: 301,
      },
    ];
  },
};

export default withMDX(config);
