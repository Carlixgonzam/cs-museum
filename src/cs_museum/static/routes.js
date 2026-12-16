import { escapeHtml, fetchJson, museumRooms, paintingImage, roomLink, routeStops } from "./common.js";

const main = document.getElementById("routes");

function stop(room, place, id) {
  return `<li data-wing="${room.key}"><a class="painting" href="${roomLink(room)}?route=${id}">
    <span class="stop-view"><span class="frame" style="--ratio: ${(room.painting ?? [16, 9]).reduce((a, b) => a / b).toFixed(3)}">${paintingImage(room)}</span></span>
    <span class="painting-name">${escapeHtml(room.topic.title)}</span>
    <span class="stop-line">${escapeHtml(place.line)}</span>
  </a></li>`;
}

function corridor(id, route, rooms) {
  const stops = routeStops(route, rooms);
  const wings = [...new Set(stops.map(({ room }) => room.course.name))];
  return `<section class="route" id="${id}">
    <header class="page">
      <h2>${escapeHtml(route.title)}</h2>
      <p>${escapeHtml(route.text)}</p>
      <p class="route-wings">${stops.length} salas de ${escapeHtml(new Intl.ListFormat("es").format(wings))}. <a href="${roomLink(stops[0].room)}?route=${id}">Empezar</a></p>
    </header>
    <ol class="corridor">${stops.map((place) => stop(place.room, place, id)).join("")}</ol>
  </section>`;
}

async function load() {
  const data = await fetchJson("/api/museum");
  const rooms = museumRooms(data);
  main.innerHTML = Object.entries(data.routes).map(([id, route]) => corridor(id, route, rooms)).join("");
  if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
}

load().catch((error) => {
  main.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
