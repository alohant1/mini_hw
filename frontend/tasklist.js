const domain = 'http://localhost:8000/api/v1/'

const list = document.querySelector('#list');
const itemId = document.querySelector('#id');
const itemName = document.querySelector('#name')

async function loadItem(evt) {
    evt.preventDefault();
    const result = await fetch(evt.target.href);
    if (result.ok) {
        const data = await result.json();
        itemId.value = data.id;
        itemName.value = data.task;
    } else {
        console.log(result.statusText)
    }
}
async function deleteItem(evt) {
    evt.preventDefault();
    console.log(evt.target.href);
    const result = await fetch(evt.target.href, { method: 'DELETE' });
    if (result.ok) {
        loadList();
    } else {
        console.log(result.statusText);
    }
}

async function loadList() {
    const result = await fetch(`${domain}tasklist/`);
    if (result.ok) {
        const data = await result.json();
        let s = '', t;
        for (let i = 0; i < data.length; i++) {
            t = data[i];
            s += `<li>${t.task}|| Описание: ${t.desc}
                        <a href="${domain}tasklist/${t.id}/" class="detail">Вывести</a>
                        <a href="${domain}tasklist/${t.id}/" class="delete">Удалить</a>  
                  </li>`;
        }
        list.innerHTML = s;
        let links = list.querySelectorAll('ul li a.detail');
        links.forEach((link) => {
            link.addEventListener('click', loadItem)
        })
        links = list.querySelectorAll('ul li a.delete');
        links.forEach((link) => {
            link.addEventListener('click', deleteItem);
        })
    } else {
        console.log(result.statusText)
    }
}

loadList();

itemName.form.addEventListener('submit', async (evt) =>{
    evt.preventDefault();
    let url, method;
    if (itemId.value) {
        url = `${domain}tasklist/${itemId.value}/`;
        method = 'PUT';
    } else {
        url = `${domain}tasklist/`;
        method = 'POST';
    }
    const result = await fetch(url, {
        method: method,
        body: JSON.stringify({name: itemName.value}),
        headers: { 'Content-type': 'application/json' }
    });
    if (result.ok) {
        loadList();
        itemName.form.reset();
        itemId.value = '';
    } else {
        console.log(result.statusText)
    }
});