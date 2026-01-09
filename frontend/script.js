function getRecommendations() {
    let movie = document.getElementById("movieInput").value.trim();

    if (movie === "") {
        alert("Please enter a movie name");
        return;
    }

    fetch(`http://127.0.0.1:5000/recommend?movie=${movie}`)
        .then(response => response.json())
        .then(data => {
            let container = document.getElementById("movies");
            container.innerHTML = "";

            if (data.error) {
                container.innerHTML = `<p>${data.error}</p>`;
                return;
            }

            data.forEach(m => {
                container.innerHTML += `
                    <div class="movie-card">
                        <img src="${m.poster}">
                        <h4>${m.title}</h4>
                    </div>
                `;
            });
        })
        .catch(error => {
            alert("Backend not reachable");
            console.error(error);
        });
}
