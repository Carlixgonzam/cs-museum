import { escapeHtml, fetchJson, museumRooms, paintingImage, roomLink, routeStops } from "./common.js";

const main = document.getElementById("routes");

function stop(room, id) {
  return `<li data-wing="${room.key}"><a class="stop" href="${roomLink(room)}?route=${id}">
    <span class="frame">${paintingImage(room)}</span>
    <span class="stop-name">${escapeHtml(room.topic.title)}</span>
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
    <ol class="corridor${stops.length > 7 ? " two-rows" : ""}">${stops.map((place) => stop(place.room, id)).join("")}</ol>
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
