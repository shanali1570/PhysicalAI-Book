import { test, expect } from '@playwright/test';

test.describe('Textbook Navigation', () => {
  test.beforeEach(async ({ page }) => {
    // Assuming Docusaurus serves the site on localhost:3000 during development
    await page.goto('http://localhost:3000');
  });

  test('should navigate to Module 1 and display content', async ({ page }) => {
    // Click on a navigation link for Module 1
    await page.getByRole('link', { name: 'Module 1: Robotic Nervous System' }).click();

    // Expect to be on the Module 1 page
    await expect(page).toHaveURL(/.*docs\/module1\/introduction/);

    // Expect some content from Module 1 to be visible
    await expect(page.getByRole('heading', { name: 'Introduction to Physical AI' })).toBeVisible();
    await expect(page.locator('article')).toContainText('This module introduces the foundational concepts of Physical AI.');
  });

  test('should navigate through weeks within a module', async ({ page }) => {
    // Navigate to Module 1 first
    await page.getByRole('link', { name: 'Module 1: Robotic Nervous System' }).click();

    // Click on a link for Week 2 within Module 1 (assuming sidebar navigation)
    await page.getByRole('link', { name: 'Week 2: AI-Driven Sensorimotor Control' }).click();

    // Expect to be on the Week 2 page
    await expect(page).toHaveURL(/.*docs\/module1\/week2/);

    // Expect some content from Week 2 to be visible
    await expect(page.getByRole('heading', { name: 'AI-Driven Sensorimotor Control' })).toBeVisible();
  });

  test('should handle missing content gracefully', async ({ page }) => {
    // Attempt to navigate to a non-existent page
    await page.goto('http://localhost:3000/docs/non-existent-page');

    // Expect a 404 page or similar error message
    await expect(page.getByRole('heading', { name: 'Page Not Found' })).toBeVisible();
  });

  // Add more tests for search functionality, responsiveness, internal links, etc.
});
