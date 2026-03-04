from selene import browser, be, have

browser.open('https://duckduckgo.com/')
browser.element('[name="q"]').should(be.blank).type('qa.guru').press_enter()
browser.element('html').should(have.text('QA.GURU'))

# browser.element('[id="search"]').should(have.text('QA.GURU: Курсы тестировщиков'))
