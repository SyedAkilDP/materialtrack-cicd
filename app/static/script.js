const inventory = document.getElementById("inventory");
const results = document.getElementById("results");
const message = document.getElementById("message");

const metrics = [
	"total_records",
	"sufficient_stock",
	"low_stock",
	"invalid_records",
	"duplicate_records"
];

document.getElementById("sample").addEventListener("click", async () => {
	try {
		const response = await fetch("/sample");

		if (!response.ok) {
			throw new Error("Unable to load sample data");
		}

		const data = await response.json();
		inventory.value = JSON.stringify(data, null, 2);
		message.textContent = "Sample inventory loaded.";
	} catch (error) {
		message.textContent = error.message;
	}
});

document.getElementById("validate").addEventListener("click", async () => {
	try {
		const records = JSON.parse(inventory.value);

		const response = await fetch("/validate", {
			method: "POST",
			headers: {
				"Content-Type": "application/json"
			},
			body: JSON.stringify(records)
		});

		const data = await response.json();

		if (!response.ok) {
			throw new Error(data.error || "Validation failed");
		}

		metrics.forEach(key => {
			document.getElementById(key).textContent = data.summary[key];
		});

		results.replaceChildren();

		data.results.forEach(record => {
			const row = document.createElement("tr");

			["id", "material", "quantity", "minimum_stock", "status"]
				.forEach(key => {
					const cell = document.createElement("td");
					cell.textContent = record[key] ?? "Missing";

					if (key === "status") {
						cell.className = "status-" +
							record.status.toLowerCase().replaceAll(" ", "-");
					}

					row.appendChild(cell);
				});

			results.appendChild(row);
		});

		message.textContent = "Inventory validation completed.";
	} catch (error) {
		message.textContent = error.message;
	}
});

document.getElementById("clear").addEventListener("click", () => {
	inventory.value = "";
	results.replaceChildren();
	message.textContent = "";

	metrics.forEach(key => {
		document.getElementById(key).textContent = "0";
	});
});
