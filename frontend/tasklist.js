const domain = 'http://localhost:8000/api/v1/'

const list = document.querySelector('#list');

async function loadList() {
    const result = await fetch(`${domain}tasklist/`);
    if (result.ok) {
        const data = await result.json();
        let s = '', t;
        for (let i = 0; i < data.length; i++) {
            t = data[i];
            s += `<li>${t.task}|| Описание: ${t.desc}</li>`;
        }
        list.innerHTML = s;
    } else {
        console.log(result.statusText)
    }
}

loadList();