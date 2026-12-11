class Tile
{
    alive
    alive_next
    x
    y
    constructor(x, y)
    {
        this.alive = false;
        this.alive_next = false;
        this.x = x;
        this.y = y;
    }
}

function buildArray()
{
    map = [];
    for (let i = 0; i < 10; i++)
    {
        let row = [];
        for (let j = 0; j < 10; j++)
        {
            row.push(new Tile(i, j));
        }
        map.push(row);
    }
    return map;
}

function click(event)
{
    let x = event.target.getAttribute("x");
    let y = event.target.getAttribute("y");
    if (event.target.classList.contains("black"))
    {
        event.target.classList.remove("black");
        gameMap[x][y].alive = false;
    }
    else
    {
        event.target.classList.add("black");
        gameMap[x][y].alive = true;
    }
}


function genreateTable()
{
    let table = document.getElementById("table");
    for (let i = 0; i < 10; i++)
    {
        let tr = document.createElement("tr");
        for (let j = 0; j < 10; j++)
        {
            let td = document.createElement("td");
            let tile = document.createElement("div");
            tile.classList.add("tile");
            tile.setAttribute("x", j);
            tile.setAttribute("y", i);
            td.appendChild(tile);
            tr.appendChild(td);
            tile.onclick = click;
        }
        table.appendChild(tr);
    }
}

function countNeighbours(x, y)
{
    let counter = 0;
    for (let i = -1; i <= 1; i++)
    {
        for (let j = -1; j <= 1; j++)
        {
            if (x + i < 0 || x + i >= 10 || y + j < 0 || y + j >= 10)
                continue;
            if (i == 0 && j == 0)
                continue;
            if (gameMap[x + i][y + j].alive)
                counter++;
        }
    }
    return counter;
}

function nextState()
{
    for (let i = 0; i < 10; i++)
    {
        for (let j = 0; j < 10; j++)
        {
            let neighbours = countNeighbours(i, j);
            if (gameMap[i][j].alive && neighbours < 2)
                gameMap[i][j].alive_next = false;
            if (gameMap[i][j].alive && (neighbours == 2 || neighbours == 3))
                gameMap[i][j].alive_next = true;
            if (gameMap[i][j].alive && neighbours > 3)
                gameMap[i][j].alive_next = false;
            if (!gameMap[i][j].alive && neighbours == 3)
                gameMap[i][j].alive_next = true;
            if (!gameMap[i][j].alive && neighbours != 3)
                gameMap[i][j].alive_next = false;
        }
    }

    for (let i = 0; i < 10; i++)
    {
        for (let j = 0; j < 10; j++)
        {
            gameMap[i][j].alive = gameMap[i][j].alive_next
        }
    }
}

function drawState()
{
    let table = document.getElementById("table");
    for (let i = 1; i < 11; i++)
    {
        for (let j = 0; j < 10; j++)
        {
            let tile = table.childNodes[i].childNodes[j].firstChild;
            if (gameMap[j][i - 1].alive)
            {
                tile.classList.add("black");
            }
            else if (tile.classList.contains("black"))
            {
                tile.classList.remove("black");
            }
        }
    }
}

document.onload = genreateTable();
let gameMap = buildArray();
drawState();
let btn = document.getElementById("btn").onclick = function()
{
    nextState();
    drawState();
}