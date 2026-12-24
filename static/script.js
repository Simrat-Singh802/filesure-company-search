
const searchInput = document.getElementById("searchInput");
const stateFilter = document.getElementById("stateFilter");
const statusFilter = document.getElementById("statusFilter");
const resultsDiv = document.getElementById("results");
const resultCount = document.getElementById("resultCount");
const searchButton = document.getElementById("searchButton");


// Load state and status filters from backend
async function loadFilters() {
    try {
        const response = await fetch("/options");

        if (!response.ok) {
            throw new Error("Could not load filters");
        }

        const data = await response.json();

        data.states.forEach(state => {
            const option = document.createElement("option");
            option.value = state;
            option.textContent = state;
            stateFilter.appendChild(option);
        });

        data.statuses.forEach(status => {
            const option = document.createElement("option");
            option.value = status;
            option.textContent = status;
            statusFilter.appendChild(option);
        });

    } catch (error) {
        console.error("Could not load filters:", error);
    }
}


// Search companies
async function searchCompanies() {
    const query = searchInput.value.trim();
    const state = stateFilter.value;
    const status = statusFilter.value;

    // Validate empty input
    if (!query) {
        resultsDiv.innerHTML = `
            <div class="empty-state">
                <h3>Please enter a company name or registration number.</h3>
            </div>
        `;
        resultCount.textContent = "";
        return;
    }

    // Validate maximum query length
    if (query.length > 150) {
        resultsDiv.innerHTML = `
            <div class="empty-state">
                <h3>Search query is too long</h3>
                <p>Please keep your search within 150 characters.</p>
            </div>
        `;
        resultCount.textContent = "";
        return;
    }

    searchButton.disabled = true;
    searchButton.textContent = "Searching...";

    resultsDiv.innerHTML = `
        <div class="empty-state">Searching companies...</div>
    `;

    try {
        const params = new URLSearchParams({
            q: query,
            state: state,
            status: status
        });

        const response = await fetch(`/search?${params}`);

        if (!response.ok) {
            throw new Error("Search request failed");
        }

        const data = await response.json();

        // Update result count
        resultCount.textContent = `${data.results.length} companies found`;

        // Handle empty results and backend validation messages
        if (data.results.length === 0) {
            resultsDiv.innerHTML = `
                <div class="empty-state">
                    <h3>${escapeHTML(data.message || "No matching companies found.")}</h3>
                    <p>Try another spelling or remove a filter.</p>
                </div>
            `;
            return;
        }

        // Display company results
        resultsDiv.innerHTML = data.results.map(company => `
            <article class="company-card">
                <h3>${escapeHTML(company.name)}</h3>

                <div class="company-number">
                    Registration No: ${escapeHTML(company.company_number)}
                </div>

                <div class="company-details">
                    <div>
                        <div class="detail-label">State</div>
                        <div class="detail-value">${escapeHTML(company.state)}</div>
                    </div>

                    <div>
                        <div class="detail-label">Status</div>
                        <div class="detail-value">
                            <span class="status">${escapeHTML(company.status)}</span>
                        </div>
                    </div>

                    <div>
                        <div class="detail-label">Incorporated</div>
                        <div class="detail-value">${escapeHTML(company.incorporated)}</div>
                    </div>

                    <div>
                        <div class="detail-label">Previous name</div>
                        <div class="detail-value">
                            ${escapeHTML(company.old_name || "Not available")}
                        </div>
                    </div>

                    <div>
                        <div class="detail-label">Paid-up capital</div>
                        <div class="detail-value">
                            ${formatCurrency(company.paid_up_capital_inr)}
                        </div>
                    </div>
                </div>

                <div class="match-score">
                    Match score: ${Number(company.match_score)}%
                    · Matched by: ${escapeHTML(company.matched_field)}
                </div>
            </article>
        `).join("");

    } catch (error) {
        resultsDiv.innerHTML = `
            <div class="empty-state">
                <h3>Something went wrong</h3>
                <p>Please try again.</p>
            </div>
        `;

        resultCount.textContent = "";
        console.error(error);

    } finally {
        searchButton.disabled = false;
        searchButton.textContent = "Search";
    }
}


// Prevent HTML injection
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}


// Format Indian currency
function formatCurrency(value) {
    const number = Number(value);

    if (!Number.isFinite(number)) {
        return "Not available";
    }

    return "₹" + number.toLocaleString("en-IN");
}


// Clear all filters and search input
function clearFilters() {
    stateFilter.value = "";
    statusFilter.value = "";
    searchInput.value = "";

    resultsDiv.innerHTML = `
        <div class="empty-state">
            <h3>Ready to search?</h3>
            <p>Enter a company name or registration number above.</p>
        </div>
    `;

    resultCount.textContent = "";
}


// Search when Enter key is pressed
searchInput.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        searchCompanies();
    }
});


// Automatically search when state changes
stateFilter.addEventListener("change", () => {
    if (searchInput.value.trim()) {
        searchCompanies();
    }
});


// Automatically search when status changes
statusFilter.addEventListener("change", () => {
    if (searchInput.value.trim()) {
        searchCompanies();
    }
});


// Load filters when page opens
loadFilters();
