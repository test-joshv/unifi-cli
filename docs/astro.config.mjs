// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
	integrations: [
		starlight({
			title: 'unifi-cli docs',
			description: 'A terminal-first CLI for managing UniFi Network controllers',
			social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/test-joshv/unifi-cli' }],
			sidebar: [
				{
					label: 'Getting Started',
					items: [
						{ label: 'Installation', slug: 'getting-started/installation' },
						{ label: 'Authentication', slug: 'getting-started/authentication' },
					],
				},
				{
					label: 'Commands',
					items: [
						{ label: 'Devices', slug: 'commands/devices' },
						{ label: 'Clients', slug: 'commands/clients' },
						{ label: 'Config', slug: 'commands/config' },
						{ label: 'Sites', slug: 'commands/sites' },
						{ label: 'Networks', slug: 'commands/networks' },
					],
				},
			],
		}),
	],
});
