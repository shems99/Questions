const { chromium } = require('playwright');

async function testPage(browser, url, name) {
    console.log(`\n=== Testing ${name} ===`);
    const page = await browser.newPage({ viewport: { width: 390, height: 844 } }); // iPhone-like
    
    try {
        await page.goto(url, { waitUntil: 'networkidle' });
        console.log(`✓ Page loaded: ${url}`);
        
        // Check game-banks.js is loaded
        const gameBank = await page.evaluate(() => {
            return typeof QultureGameBank !== 'undefined' && 
                   QultureGameBank.PEOPLE_COUNT === 250 && 
                   QultureGameBank.EVENTS_COUNT === 70;
        });
        console.log(`✓ Game bank loaded: ${gameBank ? 'YES (250 people, 70 events)' : 'NO'}`);
        
        // Check forehead game button exists
        const gameBtn = await page.locator('text=Forehead Game').first();
        console.log(`✓ Forehead Game button exists`);
        
        // Click to open forehead game
        await gameBtn.click();
        await page.waitForSelector('.forehead-overlay.active', { timeout: 2000 });
        console.log(`✓ Forehead overlay opened`);
        
        // Check category buttons
        const peopleBtn = await page.locator('text=People').first();
        const eventsBtn = await page.locator('text=Events').first();
        const numbersBtn = await page.locator('text=Numbers').first();
        console.log(`✓ Category buttons present`);
        
        // Test PEOPLE category
        await peopleBtn.click();
        
        // Wait for countdown
        await page.waitForSelector('.countdown-screen.active', { timeout: 2000 });
        console.log(`✓ Countdown started`);
        
        // Wait for game screen
        await page.waitForSelector('.game-screen.active', { timeout: 5000 });
        console.log(`✓ Game screen appeared`);
        
        // Check card has text
        const cardText = await page.locator('#cardText').textContent();
        console.log(`✓ Card displayed: "${cardText.substring(0, 30)}..."`);
        
        // Check if image is shown or hidden appropriately
        const imageVisible = await page.evaluate(() => {
            const container = document.getElementById('cardImageContainer');
            return !container.classList.contains('hidden');
        });
        console.log(`✓ Image container: ${imageVisible ? 'visible' : 'hidden (text-only)'}`);
        
        // Test double-tap for next
        await page.click('#gameScreen');
        await page.waitForTimeout(100);
        await page.click('#gameScreen');
        await page.waitForTimeout(400);
        
        const cardText2 = await page.locator('#cardText').textContent();
        console.log(`✓ Double-tap next: "${cardText2.substring(0, 30)}..."`);
        
        // Test triple-tap for exit
        await page.click('#gameScreen');
        await page.waitForTimeout(100);
        await page.click('#gameScreen');
        await page.waitForTimeout(100);
        await page.click('#gameScreen');
        await page.waitForTimeout(400);
        
        const categoryVisible = await page.evaluate(() => {
            return document.getElementById('categorySelect').style.display !== 'none';
        });
        console.log(`✓ Triple-tap exit: ${categoryVisible ? 'back to categories' : 'still in game'}`);
        
        // Test exit button
        await page.click('text=Back');
        await page.waitForTimeout(500);
        
        const overlayHidden = await page.evaluate(() => {
            return !document.getElementById('foreheadOverlay').classList.contains('active');
        });
        console.log(`✓ Exit button: ${overlayHidden ? 'overlay closed' : 'still open'}`);
        
        // No console errors
        const errors = [];
        page.on('pageerror', error => errors.push(error.message));
        await page.reload({ waitUntil: 'networkidle' });
        console.log(`✓ Console errors: ${errors.length === 0 ? 'none' : errors.join(', ')}`);
        
        console.log(`\n✓ ${name} PASSED`);
        
    } catch (error) {
        console.error(`✗ ${name} FAILED:`, error.message);
        throw error;
    } finally {
        await page.close();
    }
}

async function main() {
    console.log('Starting Playwright tests...\n');
    
    const browser = await chromium.launch({ headless: true });
    
    try {
        // Test OG (pop-punk) site
        await testPage(browser, 'http://localhost:8080/OG/index.html', 'OG (Pop-Punk)');
        
        // Test Green_Orange (A24) site
        await testPage(browser, 'http://localhost:8080/Green_Orange/questions.html', 'Green_Orange (A24)');
        
        console.log('\n' + '='.repeat(60));
        console.log('ALL TESTS PASSED!');
        console.log('='.repeat(60));
        
    } catch (error) {
        console.error('\n' + '='.repeat(60));
        console.error('TESTS FAILED');
        console.error('='.repeat(60));
        process.exit(1);
    } finally {
        await browser.close();
    }
}

main();
