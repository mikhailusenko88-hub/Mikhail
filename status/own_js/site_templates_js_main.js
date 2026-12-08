// Убираем "висячие" предлоги/союзы в текстовых блоках.
(function () {
    const TEXT_SELECTOR = "p, span, h1, h2, h3, h4, h5, h6, li, dt, dd, a, button";
    const NON_BREAKING_WORDS = new Set([
        // Предлоги
        "без", "близ", "в", "во", "вне", "внутри", "для", "до", "за", "из", "изо",
        "к", "ко", "кроме", "меж", "между", "на", "над", "о", "об", "обо", "от",
        "ото", "перед", "передо", "по", "под", "подо", "при", "про", "с", "со",
        "у", "через",
        // Союзы
        "а", "да", "и", "или", "либо", "но", "что", "чтоб", "чтобы", "как", "так",
        "если", "когда", "хотя", "пока", "ибо", "дабы", "чем",
        // Частицы
        "бы", "б", "же", "ж", "ли", "ль", "не", "ни", "то", "вот", "уж", "вон",
        // Местоимения и формы, которые часто висят
        "я", "ты", "он", "она", "оно", "мы", "вы", "они",
        "мне", "мной", "мною", "тебе", "тобой", "тобою",
        "нам", "нами", "вам", "вами", "им", "ими", "их",
        "его", "ее", "её", "ему", "ей", "ей", "нею", "нею",
        "нас", "вас", "тех", "тем", "тому", "том", "той", "тот", "та", "те",
        "этот", "эта", "это", "эти", "эту", "этой", "этом", "эту",
        "кто", "кого", "кому", "кем", "ком", "что", "чего", "чему", "чем",
        "который", "которая", "которые", "которых", "которому", "которым"
    ]);
    const MAX_WORD_LENGTH = 3;
    const PREPOSITIONS_PATTERN = Array.from(NON_BREAKING_WORDS)
        .filter(function (word) {
            return word.length <= MAX_WORD_LENGTH;
        })
        .join("|");
    const SHORT_WORD_REGEX = new RegExp(
        `(?:^|(?<=[\\s\\u00A0([{"«„]))(${PREPOSITIONS_PATTERN})(?:[\\s\\u00A0]+)(?=\\S)`,
        "giu"
    );

    function fixWidowsInText(text) {
        let prev = text;
        let next = prev.replace(SHORT_WORD_REGEX, function (match, word) {
            return `${word}\u00A0`;
        });

        let guard = 0;
        while (next !== prev && guard < 5) {
            prev = next;
            next = prev.replace(SHORT_WORD_REGEX, function (match, word) {
                return `${word}\u00A0`;
            });
            guard += 1;
        }

        return next;
    }

    function applyToElement(element) {
        const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
        let textNode = walker.nextNode();
        while (textNode) {
            if (textNode.parentElement && !textNode.parentElement.closest("[contenteditable='true']")) {
                const original = textNode.nodeValue || "";
                const updated = fixWidowsInText(original);
                if (updated !== original) {
                    textNode.nodeValue = updated;
                }
            }
            textNode = walker.nextNode();
        }
    }

    function run() {
        document.querySelectorAll(TEXT_SELECTOR).forEach(applyToElement);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", run);
    } else {
        run();
    }

    // Для динамического контента.
    const observer = new MutationObserver(function (mutations) {
        for (const mutation of mutations) {
            for (const node of mutation.addedNodes) {
                if (node.nodeType === Node.ELEMENT_NODE) {
                    if (node.matches && node.matches(TEXT_SELECTOR)) {
                        applyToElement(node);
                    }
                    if (node.querySelectorAll) {
                        node.querySelectorAll(TEXT_SELECTOR).forEach(applyToElement);
                    }
                }
            }
        }
    });

    observer.observe(document.documentElement, { childList: true, subtree: true });
})();

// Разметка <br> во всех .uk-text-lead: пары → .mobile-gap, одиночные → .mobile-hide-br (см. main.css).
(function () {
    const SELECTOR = ".uk-text-lead";

    function processLeadNode(node) {
        if (node.nodeType !== 1) return;
        if (node.dataset.leadBrMarkup) return;

        if (node.matches(SELECTOR)) {
            node.innerHTML = node.innerHTML
                .replace(/<br\s*\/?>\s*<br\s*\/?>/gi, '<span class="mobile-gap"></span>')
                .replace(/<br\s*\/?>/gi, '<br class="mobile-hide-br">');
            node.dataset.leadBrMarkup = "1";
            return;
        }

        if (node.querySelectorAll) {
            node.querySelectorAll(SELECTOR).forEach(function (el) {
                processLeadNode(el);
            });
        }
    }

    function runAll() {
        document.querySelectorAll(SELECTOR).forEach(function (el) {
            processLeadNode(el);
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", runAll);
    } else {
        runAll();
    }

    new MutationObserver(function (mutations) {
        for (const mutation of mutations) {
            for (const node of mutation.addedNodes) {
                if (node.nodeType === 1) {
                    processLeadNode(node);
                }
            }
        }
    }).observe(document.documentElement, { childList: true, subtree: true });
})();

// iOS-фолбэк для hero-видео: UIKit ставит preload="none" при autoplay: inview,
// и Safari на части iPhone отклоняет первый play() (вызов не из жеста).
// Повторяем попытку запуска, когда видео в зоне видимости.
(function () {
    const video = document.querySelector(".uk-cover-container video");
    if (!video) return;

    const isInView = function () {
        const rect = video.getBoundingClientRect();
        return rect.bottom > 0 && rect.top < (window.innerHeight || document.documentElement.clientHeight);
    };

    const tryPlay = function () {
        if (video.paused && video.readyState > 0 && isInView()) {
            video.play().catch(function () {});
        }
    };

    // Первая попытка — после загрузки метаданных и небольшой задержки.
    video.addEventListener("loadedmetadata", function () {
        setTimeout(tryPlay, 500);
    });
    setTimeout(tryPlay, 2500);

    // Повтор при первом касании/клике — покрывает Low Data Mode и строгие iOS.
    ["touchstart", "click"].forEach(function (eventName) {
        document.addEventListener(eventName, tryPlay, { passive: true, capture: true });
    });
})();
