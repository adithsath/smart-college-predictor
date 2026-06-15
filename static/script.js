async function predictCollege() {

    const rank =
        document.getElementById("rank").value;

    const category =
        document.getElementById("category").value;

    const quota =
        document.getElementById("quota").value;

    const resultBox =
        document.getElementById("resultBox");

    resultBox.innerHTML = `

        <div class="result-card">

            <h2>
                ⚡ Predicting Your Future...
            </h2>

        </div>

    `;

    const response = await fetch("/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            rank: parseInt(rank),
            category: category,
            quota: quota

        })

    });

    const data = await response.json();

    setTimeout(() => {

        resultBox.innerHTML = `

            <div class="result-card">

                <h2>
                    🎯 Prediction Result
                </h2>

                <p>

                    <strong>🏫 Predicted College:</strong>

                    ${data.college}

                </p>

                <p>

                    <strong>📚 Predicted Branch:</strong>

                    ${data.branch}

                </p>

                <p>

                    <strong>🔥 Admission Chance:</strong>

                    ${data.chance}

                </p>

                <p>

                    <strong>📈 Opening Rank:</strong>

                    ${data.opening_rank}

                </p>

                <p>

                    <strong>📉 Closing Rank:</strong>

                    ${data.closing_rank}

                </p>

                <p>

                    <strong>📊 Previous Year Cutoff:</strong>

                    ${data.cutoff}

                </p>

                <div class="college-list">

                    <h2>

                        Available Colleges

                    </h2>

                    ${data.available_colleges.map(college => `

                        <div class="college-item">

                            ${college}

                        </div>

                    `).join("")}

                </div>

            </div>

        `;

    }, 1200);
}

/* mouse interactive glow */

const card =
document.getElementById("card");

document.addEventListener("mousemove", (e) => {

    const x =
    (window.innerWidth / 2 - e.pageX) / 35;

    const y =
    (window.innerHeight / 2 - e.pageY) / 35;

    card.style.transform =
    `rotateY(${x}deg) rotateX(${-y}deg)`;

});