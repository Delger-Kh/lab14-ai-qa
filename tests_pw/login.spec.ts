import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Ажил 3: AI-ийн санал болгосон (self-healing) локатор — prompts/ajil3.md, хувилбар #2.
// #loginBtn-ийг орлох CSS локатор нь v2-ийн DOM-д тохирсон тул зөвхөн demo-v2.html дээр ажиллана
// (v1-д auth-form класс байхгүй). Тиймээс хуудсыг DEMO-оос биш, шууд v2 гэж заав.
test('self-healing (AI) локатор — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  await page.locator('form.auth-form button[type="submit"]').click();
});

// Ажил 3: семантик локатор — id/class-аас биш, үүрэг (button) ба харагдах нэрээр хайна.
// DEMO-гоор v1, v2 хоёуланд ажиллуулна:  npx playwright test -g семантик
test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
