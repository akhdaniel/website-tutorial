
function initMap() {
    const map = new google.maps.Map(document.getElementById("map"), {
        zoom: 4,
        center: { lat: -2.5489, lng: 118.0149 }, // Center Indonesia
    });

    fetch("/maps/partners/data", {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
        }
    })
    .then(response => response.json())
    .then(data => {
        data.forEach(partner => {
            new google.maps.Marker({
                position: { lat: partner.lat, lng: partner.lng },
                map: map,
                title: partner.name + " - " + partner.city,
            });
        });
    });
}
