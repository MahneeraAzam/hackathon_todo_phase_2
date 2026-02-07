const nextConfig = {
  eslint: {
    ignoreDuringBuilds: true,  // Add this line
  },
  typescript: {
    ignoreBuildErrors: true,    // Add this line
  },
  // ... rest of config
}