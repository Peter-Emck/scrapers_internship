const videoLinks = document.querySelectorAll('a[href*="/video/"]');
const hrefs = Array.from(videoLinks).map(link => link.href);

const toRemove = "https://www.tiktok.com/";
const UniqueId = hrefs.map(href => href.replace(toRemove, ""));

const now = new Date();
const dateTime = now.toISOString();

const csvRows = hrefs.map((href, i) => [UniqueId[i], href, dateTime]);



return csvRows;



