odoo.define('vit_website_gantt.gantt_init', [], function (require) {
    $('document').ready(() => {

        if (!document.getElementById('gantt_here'))
            return 
        gantt.config.xml_date = "%d-%m-%Y";
        gantt.init("gantt_here");

        fetch("/gantt/chart/data", {
            method: "GET",
            headers: {
                "Content-Type": "application/json",
            }
        })
        .then(response => response.json())
        .then(data => {
            gantt.parse(data);
        });
    });
});
