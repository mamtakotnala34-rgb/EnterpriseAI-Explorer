/* ==========================================================
   EnterpriseAI Explorer - Interactive Client-Side Controls
   ========================================================== */

document.addEventListener("DOMContentLoaded", function () {
    initMobileNav();
    initHomepageTechTabs();
    initDepartmentInspector();
    initUseCaseLiveFilter();
    initTechnologyExplorerTabs();
    initBenefitsDepartmentTabs();
    initEthicsScenarioSimulator();
});

function initMobileNav() {
    const toggleBtn = document.getElementById("navToggle");
    const navMenu = document.getElementById("mainNav");
    if (!toggleBtn || !navMenu) return;

    toggleBtn.addEventListener("click", function () {
        const isOpen = navMenu.classList.toggle("open");
        toggleBtn.setAttribute("aria-expanded", String(isOpen));
    });
}

function initHomepageTechTabs() {
    const buttons = document.querySelectorAll("[data-tech-target]");
    const panels = document.querySelectorAll(".tech-tab-panel");
    if (!buttons.length || !panels.length) return;

    buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            const targetId = btn.getAttribute("data-tech-target");

            buttons.forEach(function (b) {
                b.classList.remove("active");
                b.setAttribute("aria-selected", "false");
            });
            panels.forEach(function (panel) {
                panel.classList.remove("active");
            });

            btn.classList.add("active");
            btn.setAttribute("aria-selected", "true");
            const activePanel = document.getElementById(targetId);
            if (activePanel) {
                activePanel.classList.add("active");
            }
        });
    });
}

function initDepartmentInspector() {
    const previewButtons = document.querySelectorAll(".dept-preview-btn");
    const inspector = document.getElementById("deptInspector");
    const data = window.DEPARTMENTS_DATA;
    if (!previewButtons.length || !inspector || !data) return;

    const titleEl = document.getElementById("inspectorTitle");
    const introEl = document.getElementById("inspectorIntro");
    const howAiEl = document.getElementById("inspectorHowAi");
    const respListEl = document.getElementById("inspectorResponsibilities");
    const appsEl = document.getElementById("inspectorApps");
    const examplesEl = document.getElementById("inspectorExamples");
    const detailLinkEl = document.getElementById("inspectorDetailLink");
    const cards = document.querySelectorAll(".interactive-dept-card");

    previewButtons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            const deptId = btn.getAttribute("data-dept-id");
            const dept = data[deptId];
            if (!dept) return;

            cards.forEach(function (card) {
                card.classList.toggle("selected", card.getAttribute("data-dept-id") === deptId);
            });

            titleEl.textContent = dept.name;
            introEl.textContent = dept.introduction;
            howAiEl.textContent = dept.how_ai_is_used;
            detailLinkEl.href = "/departments/" + encodeURIComponent(dept.id);
            detailLinkEl.textContent = "Open Full " + dept.short_name + " Page";

            respListEl.innerHTML = "";
            dept.responsibilities.forEach(function (item) {
                const li = document.createElement("li");
                li.textContent = item;
                respListEl.appendChild(li);
            });

            appsEl.innerHTML = "";
            dept.applications.forEach(function (appName) {
                const span = document.createElement("span");
                span.className = "dept-pill";
                span.textContent = appName;
                appsEl.appendChild(span);
            });

            examplesEl.innerHTML = "";
            dept.practical_examples.forEach(function (exampleText) {
                const li = document.createElement("li");
                li.textContent = exampleText;
                examplesEl.appendChild(li);
            });

            inspector.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
    });
}

function initUseCaseLiveFilter() {
    const searchInput = document.getElementById("useCaseSearch");
    const deptSelect = document.getElementById("departmentFilter");
    const techSelect = document.getElementById("techFilter");
    const cards = document.querySelectorAll(".usecase-filterable");
    const pills = document.querySelectorAll("[data-dept-pill]");
    const visibleCountEl = document.getElementById("visibleCount");
    const emptyStateEl = document.getElementById("emptyUseCases");

    if (!searchInput || !deptSelect || !techSelect || !cards.length) return;

    function applyClientFilters() {
        const query = searchInput.value.trim().toLowerCase();
        const dept = deptSelect.value;
        const tech = techSelect.value;
        let visibleCount = 0;

        cards.forEach(function (card) {
            const matchesDept = !dept || card.getAttribute("data-dept") === dept;
            const matchesTech = !tech || card.getAttribute("data-tech") === tech;
            const haystack = card.getAttribute("data-search") || "";
            const matchesQuery = !query || haystack.includes(query);

            const isMatch = matchesDept && matchesTech && matchesQuery;
            card.classList.toggle("hidden", !isMatch);
            if (isMatch) visibleCount += 1;
        });

        if (visibleCountEl) {
            visibleCountEl.textContent = String(visibleCount);
        }
        if (emptyStateEl) {
            emptyStateEl.classList.toggle("hidden", visibleCount > 0);
        }

        pills.forEach(function (pill) {
            pill.classList.toggle("active", pill.getAttribute("data-dept-pill") === dept);
        });
    }

    searchInput.addEventListener("input", applyClientFilters);
    deptSelect.addEventListener("change", applyClientFilters);
    techSelect.addEventListener("change", applyClientFilters);

    pills.forEach(function (pill) {
        pill.addEventListener("click", function () {
            deptSelect.value = pill.getAttribute("data-dept-pill") || "";
            applyClientFilters();
        });
    });
}

function initTechnologyExplorerTabs() {
    const selectCards = document.querySelectorAll("[data-tech-select]");
    const panels = document.querySelectorAll(".tech-detail-panel");
    if (!selectCards.length || !panels.length) return;

    selectCards.forEach(function (card) {
        card.addEventListener("click", function () {
            const techId = card.getAttribute("data-tech-select");

            selectCards.forEach(function (c) {
                c.classList.remove("active");
                c.setAttribute("aria-selected", "false");
            });
            panels.forEach(function (panel) {
                panel.classList.remove("active");
            });

            card.classList.add("active");
            card.setAttribute("aria-selected", "true");
            const activePanel = document.getElementById("tech-panel-" + techId);
            if (activePanel) {
                activePanel.classList.add("active");
            }
        });
    });
}

function initBenefitsDepartmentTabs() {
    const tabButtons = document.querySelectorAll("[data-benefit-dept]");
    const panels = document.querySelectorAll(".benefit-detail-panel");
    if (!tabButtons.length || !panels.length) return;

    tabButtons.forEach(function (btn) {
        btn.addEventListener("click", function () {
            const deptId = btn.getAttribute("data-benefit-dept");

            tabButtons.forEach(function (b) {
                b.classList.remove("active");
                b.setAttribute("aria-selected", "false");
            });
            panels.forEach(function (panel) {
                panel.classList.remove("active");
            });

            btn.classList.add("active");
            btn.setAttribute("aria-selected", "true");
            const activePanel = document.getElementById("benefit-panel-" + deptId);
            if (activePanel) {
                activePanel.classList.add("active");
            }
        });
    });
}

function initEthicsScenarioSimulator() {
    const scenarioBtns = document.querySelectorAll("[data-scenario-id]");
    const panels = document.querySelectorAll(".scenario-panel");
    if (!scenarioBtns.length || !panels.length) return;

    scenarioBtns.forEach(function (btn) {
        btn.addEventListener("click", function () {
            const scId = btn.getAttribute("data-scenario-id");

            scenarioBtns.forEach(function (b) {
                b.classList.remove("active");
                b.setAttribute("aria-selected", "false");
            });
            panels.forEach(function (p) {
                p.classList.remove("active");
            });

            btn.classList.add("active");
            btn.setAttribute("aria-selected", "true");
            const activePanel = document.getElementById("scenario-panel-" + scId);
            if (activePanel) {
                activePanel.classList.add("active");
            }
        });
    });

    panels.forEach(function (panel) {
        const checkboxes = panel.querySelectorAll(".oversight-check");
        const statusEl = panel.querySelector(".oversight-status");
        if (!checkboxes.length || !statusEl) return;

        checkboxes.forEach(function (cb) {
            cb.addEventListener("change", function () {
                const checkedCount = Array.from(checkboxes).filter(function (item) {
                    return item.checked;
                }).length;

                if (checkedCount === checkboxes.length) {
                    statusEl.textContent = "Oversight complete: Human judgment and AI insights aligned responsibly.";
                } else {
                    statusEl.textContent = checkedCount + " of " + checkboxes.length + " oversight checks completed.";
                }
            });
        });
    });
}
