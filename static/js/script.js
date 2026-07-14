<script>

const ctx = document.getElementById('skillChart');

new Chart(ctx, {

type: 'pie',

data: {

labels: [

'Matched Skills',

'Missing Skills'

],

datasets: [{

data: [

{{ matched_skills|length }},

{{ missing_skills|length }}

],

backgroundColor: [

'#28a745',

'#dc3545'

]

}]

}

});

</script>