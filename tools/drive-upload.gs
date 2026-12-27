// Google Apps Script: receives guest photos from the /photos/ page and saves them in your Drive.
// Runs as YOU, so files count against your Google storage. Paste into script.google.com, then Deploy > Web app.
const FOLDER = "Wedding Uploads";
function folder_() {
  const p = PropertiesService.getScriptProperties(); let id = p.getProperty("fid");
  if (id) { try { return DriveApp.getFolderById(id); } catch (e) {} }
  const it = DriveApp.getFoldersByName(FOLDER);
  const f = it.hasNext() ? it.next() : DriveApp.createFolder(FOLDER);
  p.setProperty("fid", f.getId()); return f;
}
function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (!/^image\/(jpeg|png|webp|heic|heif)$/.test(d.type)) throw "type";
    const bytes = Utilities.base64Decode(d.data);
    if (bytes.length > 15 * 1024 * 1024) throw "size";
    const who = String(d.who || "Guest").replace(/[^\w .-]/g, "").trim().slice(0, 40) || "Guest";
    const ext = d.type.split("/")[1].replace("jpeg", "jpg");
    const file = folder_().createFile(Utilities.newBlob(bytes, d.type, who + "__" + Utilities.getUuid() + "." + ext));
    if (d.note) file.setDescription(String(d.note).slice(0, 300));   // the guest's note, shown in Drive details
    return ContentService.createTextOutput('{"ok":true}').setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput('{"ok":false}').setMimeType(ContentService.MimeType.JSON);
  }
}
