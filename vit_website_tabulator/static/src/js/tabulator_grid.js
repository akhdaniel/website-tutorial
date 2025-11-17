odoo.define('vit_website_tabulator.tabulator_grid', [], function (require) {
    'use strict';
    $('document').ready(()=>{
        if(!document.getElementById('partner-grid'))
            return;
        
        console.log('Tabulator widget started for #partner-grid');
        new Tabulator('#partner-grid', {
            ajaxURL: "/tabulator/grid/data",
            layout: "fitColumns",
            pagination: "local",
            paginationSize: 10,
            columns: [
                { title: "Nama", field: "name" },
                { title: "Email", field: "email" },
                { title: "Telepon", field: "phone" },
                { title: "Kota", field: "city" },
                { title: "Perusahaan", field: "company" }
            ],
        });
    })
});
