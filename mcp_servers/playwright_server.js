#!/usr/bin/env node
/**
 * Playwright MCP Server - Provides browser automation capabilities
 * Enables web scraping, testing, and browser-based interactions for multi-agent workflows
 */

const express = require('express');
const { chromium, firefox, webkit } = require('playwright');

const app = express();
app.use(express.json());

// Browser instances
let browsers = {
    chromium: null,
    firefox: null,
    webkit: null
};

// Page sessions
let pages = new Map();

app.get('/health', (req, res) => {
    res.json({ status: 'healthy', service: 'Playwright MCP Server' });
});

app.post('/browser/launch', async (req, res) => {
    try {
        const { browserType = 'chromium', options = {} } = req.body;
        
        if (!['chromium', 'firefox', 'webkit'].includes(browserType)) {
            return res.status(400).json({ error: 'Invalid browser type' });
        }
        
        const browserEngine = { chromium, firefox, webkit }[browserType];
        const browser = await browserEngine.launch(options);
        browsers[browserType] = browser;
        
        res.json({
            status: 'success',
            browserType,
            message: `${browserType} browser launched successfully`
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/new', async (req, res) => {
    try {
        const { browserType = 'chromium', sessionId } = req.body;
        
        if (!browsers[browserType]) {
            return res.status(400).json({ error: `${browserType} browser not launched` });
        }
        
        const context = await browsers[browserType].newContext();
        const page = await context.newPage();
        
        const pageId = sessionId || `page_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
        pages.set(pageId, { page, context, browserType });
        
        res.json({
            status: 'success',
            pageId,
            browserType,
            message: 'New page created successfully'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/:pageId/navigate', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { url, options = {} } = req.body;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        await page.goto(url, options);
        
        res.json({
            status: 'success',
            pageId,
            url,
            message: 'Navigation successful'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/:pageId/click', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { selector, options = {} } = req.body;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        await page.click(selector, options);
        
        res.json({
            status: 'success',
            pageId,
            selector,
            message: 'Click successful'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/:pageId/type', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { selector, text, options = {} } = req.body;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        await page.fill(selector, text, options);
        
        res.json({
            status: 'success',
            pageId,
            selector,
            message: 'Text input successful'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/page/:pageId/screenshot', async (req, res) => {
    try {
        const { pageId } = req.params;
        const options = req.query;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        const screenshot = await page.screenshot(options);
        
        res.json({
            status: 'success',
            pageId,
            screenshot: screenshot.toString('base64'),
            message: 'Screenshot captured successfully'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/page/:pageId/content', async (req, res) => {
    try {
        const { pageId } = req.params;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        const content = await page.content();
        
        res.json({
            status: 'success',
            pageId,
            content,
            message: 'Page content retrieved successfully'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/:pageId/evaluate', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { script } = req.body;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        const result = await page.evaluate(script);
        
        res.json({
            status: 'success',
            pageId,
            result,
            message: 'Script evaluation successful'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/page/:pageId/element', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { selector, property = 'textContent' } = req.query;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        const element = await page.locator(selector);
        const value = await element.getAttribute(property) || await element.textContent();
        
        res.json({
            status: 'success',
            pageId,
            selector,
            property,
            value,
            message: 'Element property retrieved successfully'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.post('/page/:pageId/waitFor', async (req, res) => {
    try {
        const { pageId } = req.params;
        const { selector, options = {} } = req.body;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page } = pages.get(pageId);
        await page.waitForSelector(selector, options);
        
        res.json({
            status: 'success',
            pageId,
            selector,
            message: 'Wait for selector completed'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.delete('/page/:pageId', async (req, res) => {
    try {
        const { pageId } = req.params;
        
        if (!pages.has(pageId)) {
            return res.status(404).json({ error: 'Page not found' });
        }
        
        const { page, context } = pages.get(pageId);
        await page.close();
        await context.close();
        pages.delete(pageId);
        
        res.json({
            status: 'success',
            pageId,
            message: 'Page closed successfully'
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/pages/list', (req, res) => {
    const pageList = Array.from(pages.keys()).map(pageId => ({
        pageId,
        browserType: pages.get(pageId).browserType
    }));
    
    res.json({
        pages: pageList,
        total: pageList.length
    });
});

app.delete('/browser/:browserType', async (req, res) => {
    try {
        const { browserType } = req.params;
        
        if (!browsers[browserType]) {
            return res.status(404).json({ error: 'Browser not found' });
        }
        
        // Close all pages for this browser
        for (const [pageId, pageData] of pages.entries()) {
            if (pageData.browserType === browserType) {
                await pageData.page.close();
                await pageData.context.close();
                pages.delete(pageId);
            }
        }
        
        await browsers[browserType].close();
        browsers[browserType] = null;
        
        res.json({
            status: 'success',
            browserType,
            message: `${browserType} browser closed successfully`
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

// Graceful shutdown
process.on('SIGINT', async () => {
    console.log('Shutting down Playwright MCP Server...');
    
    // Close all pages
    for (const [pageId, pageData] of pages.entries()) {
        try {
            await pageData.page.close();
            await pageData.context.close();
        } catch (error) {
            console.error(`Error closing page ${pageId}:`, error);
        }
    }
    
    // Close all browsers
    for (const [browserType, browser] of Object.entries(browsers)) {
        if (browser) {
            try {
                await browser.close();
            } catch (error) {
                console.error(`Error closing ${browserType} browser:`, error);
            }
        }
    }
    
    process.exit(0);
});

const PORT = process.env.PORT || 5007;
app.listen(PORT, '0.0.0.0', () => {
    console.log(`Starting Playwright MCP Server on port ${PORT}...`);
});
