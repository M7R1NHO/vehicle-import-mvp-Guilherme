const API_URL = "http://127.0.0.1:8000";


async function analyzeOpportunity() {

    try {

        // Dados do veículo
        const vehicle = {
            brand: document.getElementById("brand").value,
            model: document.getElementById("model").value,
            year: Number(document.getElementById("year").value),
            mileage: Number(document.getElementById("mileage").value),
            fuel: document.getElementById("fuel").value,
            transmission: document.getElementById("transmission").value,
            purchase_price: Number(
                document.getElementById("purchase_price").value
            ),
            origin_country: document.getElementById("origin_country").value
        };


        // Custos de importação
        const costs = {
        auction_country_fee: Number(
        document.getElementById("auction_country_fee").value
        ),

        auction_fee: Number(
        document.getElementById("auction_fee").value
        ),

        paper_invoice: Number(
        document.getElementById("paper_invoice").value
        ),

        document_copy: Number(
        document.getElementById("document_copy").value
        ),

        transport: Number(
        document.getElementById("transport").value
        ),

        optimum_service: Number(
        document.getElementById("optimum_service").value
        ),

        reduced_certificate: Number(
        document.getElementById("reduced_certificate").value
        ),

        itv: Number(
        document.getElementById("itv").value
        ),

        registration_tax: Number(
        document.getElementById("registration_tax").value
        ),

        agency: Number(
        document.getElementById("agency").value
        ),

        registration: Number(
        document.getElementById("registration").value
        ),

        college_registration_fee: Number(
        document.getElementById("college_registration_fee").value
        ),

        ivtm_management: Number(
        document.getElementById("ivtm_management").value
        ),

        courier_service: Number(
        document.getElementById("courier_service").value
        ),

        registration_tax_exemption: Number(
        document.getElementById("registration_tax_exemption").value
        ),

        traffic_registration_fee: Number(
        document.getElementById("traffic_registration_fee").value
        ),

        ivtm: Number(
        document.getElementById("ivtm").value
        ),

        washing: Number(
        document.getElementById("washing").value
        ),

        supported_vat: Number(
        document.getElementById("supported_vat").value
        ),

        sale_price_without_vat: Number(
        document.getElementById("sale_price_without_vat").value
        ),

        customer_warranty: Number(
        document.getElementById("customer_warranty").value
        ),

        warranty_cost: Number(
        document.getElementById("warranty_cost").value
        )
        };

        if (!vehicle.brand || !vehicle.model || !vehicle.origin_country) {
    alert("Please fill in all vehicle information.");
    return;
}

if (
    vehicle.year < 1900 ||
    vehicle.year > 2030 ||
    vehicle.mileage < 0 ||
    vehicle.purchase_price < 0
) {
    alert("Please enter valid vehicle information.");
    return;
}

const costValues = Object.values(costs);

if (costValues.some(value => value < 0 || Number.isNaN(value))) {
    alert("Import costs cannot be negative or invalid.");
    return;
}

        // Mostrar mensagem enquanto calcula
        const resultSection = document.getElementById("result");
        const marketSection = document.getElementById("market");

        resultSection.classList.remove("hidden");
        marketSection.classList.remove("hidden");

        document.getElementById("classification").textContent =
            "Analyzing...";


        // Enviar dados para o FastAPI
        const response = await fetch(`${API_URL}/opportunity`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                vehicle: vehicle,
                costs: costs
            })
        });


        if (!response.ok) {
            throw new Error("Erro ao analisar o veículo.");
        }


        const data = await response.json();


        // =========================
        // RESULTADO
        // =========================

        document.getElementById("score").textContent =
            data.opportunity.score;

        document.getElementById("classification").textContent =
            data.opportunity.classification;

        document.getElementById("import-cost").textContent =
            formatCurrency(data.import.total_cost);

        document.getElementById("market-average").textContent =
            formatCurrency(data.market.average_price);

        document.getElementById("margin").textContent =
            formatCurrency(data.opportunity.potential_margin);

        document.getElementById("margin-percentage").textContent =
            data.market.comparable_count > 0
            ? `${data.opportunity.margin_percentage}%`
            : "N/A";

        // =========================
        // COST BREAKDOWN
        // =========================

        document.getElementById("breakdown-purchase").textContent =
            formatCurrency(vehicle.purchase_price);

        document.getElementById("breakdown-auction").textContent =
            formatCurrency(
                costs.auction_country_fee +
                costs.auction_fee +
                costs.paper_invoice +
                costs.document_copy
        );

        document.getElementById("breakdown-transport").textContent =
            formatCurrency(
                costs.transport +
                costs.optimum_service
        );

        document.getElementById("breakdown-spain").textContent =
            formatCurrency(
                costs.reduced_certificate +
                costs.itv +
                costs.registration_tax +
                costs.agency +
                costs.registration +
                costs.college_registration_fee +
                costs.ivtm_management +
                costs.courier_service +
                costs.registration_tax_exemption +
                costs.traffic_registration_fee +
                costs.ivtm +
                costs.washing
        );

        document.getElementById("breakdown-vat").textContent =
            formatCurrency(costs.supported_vat);

        document.getElementById("breakdown-total").textContent =
            formatCurrency(data.import.total_cost);


        // =========================
        // MERCADO
        // =========================

        document.getElementById("comparable-count").textContent =
            data.market.comparable_count;

        document.getElementById("market-min").textContent =
            formatCurrency(data.market.minimum_price);

        document.getElementById("market-max").textContent =
            formatCurrency(data.market.maximum_price);


        // =========================
        // COMPARÁVEIS
        // =========================

        const comparablesContainer =
            document.getElementById("comparables");

        comparablesContainer.innerHTML = "";


        data.market.comparables.forEach(vehicle => {

            const item = document.createElement("div");

            item.className = "comparable";

            item.innerHTML = `
                <strong>
                    ${vehicle.brand} ${vehicle.model}
                </strong>

                <span>
                    ${vehicle.year}
                </span>

                <span>
                    ${vehicle.mileage.toLocaleString()} km
                </span>

                <strong>
                    ${formatCurrency(vehicle.price)}
                </strong>
            `;

            comparablesContainer.appendChild(item);
        });


    } catch (error) {

        console.error(error);

        alert(
            "Não foi possível analisar o veículo. " +
            "Verifica se o servidor FastAPI está funcionando."
        );
    }
}


// Formatar valores em euros
function formatCurrency(value) {

    return new Intl.NumberFormat("pt-PT", {
        style: "currency",
        currency: "EUR"
    }).format(value);
}

async function loadHistory() {

    try {

        const response = await fetch(`${API_URL}/analyses`);

        if (!response.ok) {
            throw new Error("Could not load analysis history.");
        }

        const analyses = await response.json();

        const historyList = document.getElementById("history-list");

        historyList.innerHTML = "";

        if (analyses.length === 0) {

            historyList.innerHTML = `
                <p>No analyses available yet.</p>
            `;

            return;
        }

        analyses.forEach(analysis => {

            const item = document.createElement("div");

            item.className = "history-item";

            item.innerHTML = `
                <div>
                    <strong>
                        ${analysis.brand} ${analysis.model}
                    </strong>

                    <span>
                        ${analysis.year} · ${analysis.origin_country}
                    </span>
                </div>

                <div>
                    <span>
                        Import Cost
                    </span>

                    <strong>
                        ${formatCurrency(analysis.import_cost)}
                    </strong>
                </div>

                <div>
                    <span>
                        Market
                    </span>

                    <strong>
                        ${formatCurrency(analysis.market_average)}
                    </strong>
                </div>

                <div>
                    <span>
                        Margin
                    </span>

                    <strong>
                        ${formatCurrency(analysis.potential_margin)}
                    </strong>
                </div>

                <div>
                    <span>
                        Score
                    </span>

                    <strong>
                        ${analysis.opportunity_score}/100
                    </strong>
                </div>

            `;

            historyList.appendChild(item);

        });

    } catch (error) {

        console.error(error);

        document.getElementById("history-list").innerHTML = `
            <p>Could not load analysis history.</p>
        `;
    }
}

loadHistory();

async function resetHistory() {

    const confirmed = confirm(
        "Are you sure you want to delete the entire analysis history?"
    );

    if (!confirmed) {
        return;
    }

    try {

        const response = await fetch(`${API_URL}/analyses`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Could not reset history.");
        }

        await loadHistory();

        alert("Analysis history has been cleared.");

    } catch (error) {

        console.error(error);

        alert("Could not reset analysis history.");
    }
}