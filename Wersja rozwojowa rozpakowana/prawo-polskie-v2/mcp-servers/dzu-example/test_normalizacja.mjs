// Testy offline konektora dzienników wojewódzkich. Kształty odpowiedzi zmierzone 2026-12-08
// (dzienniki.slask.eu camelCase, edziennik.bialystok.uw.gov.pl PascalCase, edzienniki.duw.pl rejestr).
import assert from "node:assert";
import { kodWojewodztwa, male, filtruj, rocznik, powiazania, fragment, cytat, DZIENNIKI } from "./dzu-mcp-server.js";

{ assert.strictEqual(Object.keys(DZIENNIKI).length, 16);
  assert.strictEqual(kodWojewodztwa("ds"), "DS"); assert.strictEqual(kodWojewodztwa("Województwo śląskie"), "SL");
  assert.strictEqual(kodWojewodztwa("lubelskie"), "LB"); assert.strictEqual(kodWojewodztwa("lubuskie"), "LS");
  assert.strictEqual(kodWojewodztwa("łódzkie"), "LD"); assert.strictEqual(kodWojewodztwa("XX"), null);
  assert.strictEqual(cytat("SL", 2026, 7640), "Dz. Urz. Woj. Śląskiego z 2026 r. poz. 7640");
  console.log("OK: 16 dzienników, kody i nazwy województw (LB = lubelskie, LS = lubuskie), cytat urzędowy"); }

{ const pascal = male({ Items: [{ Pos: 4882, Type: "Zarządzenie", Title: "Zarządzenie nr 65/2026 Wójta Gminy Sidra", Status: "obowiązujący",
    Promulgation: "2026-11-20T00:00:00", AnnouncementDate: "2026-12-01T14:26:20.643" }], TotalCount: 1 });
  assert.strictEqual(pascal.items[0].pos, 4882); assert.strictEqual(pascal.totalcount, 1);
  const lista = [...pascal.items, { pos: 0, title: null }, { pos: 7640, type: "Uchwała", title: "Uchwała nr 456/2026 Rady Miasta Siemianowic Śląskich w sprawie określenia wysokości stawek podatku od nieruchomości",
    status: "obowiązujący", promulgation: "2026-11-26T00:00:00", announcementdate: "2026-12-08T07:25:58" }];
  const f = filtruj(lista, "podatku od nieruchomosci SIEMIANOWIC", "SL", 2026);
  assert.strictEqual(f.trafienia.length, 1); assert.strictEqual(f.techniczne, 1);
  assert.strictEqual(f.trafienia[0].data_aktu, "2026-11-26", "na liście rocznika promulgation = data aktu");
  assert.strictEqual(f.trafienia[0].data_ogloszenia, "2026-12-08");
  console.log("OK: PascalCase → małe litery; filtr bez diakrytyków, wszystkie słowa; pozycje techniczne pominięte; daty listy"); }

{ const wolania = [];
  const pobierz = async (url) => { wolania.push(url); return { dane: url.includes("limit=") ? { items: new Array(10).fill({}), totalcount: 10 } : { items: new Array(7).fill({}), totalcount: 10 } }; };
  const r = await rocznik("DS", 2026, pobierz);
  assert.ok(r.pelny); assert.strictEqual(wolania.length, 2); assert.match(wolania[1], /limit=510&offset=0/);
  assert.ok(!wolania.some((u) => /limit=100000/.test(u)), "nigdy limit=100000 (nieaktualna kopia)");
  const n = await rocznik("DS", 2026, async () => ({ dane: { items: [{}], totalcount: 5 } }));
  assert.strictEqual(n.pelny, false);
  console.log("OK: rocznik bez limitu, przy niepełnej liście ponowienie z limit=total+500; nadal krótszy = niepełny"); }

{ const p = powiazania(male({ ActRelations: [{ RelationType: "PartialDecision", Description: "Ma rozstrzygnięcie nadzorcze (nieważność w części)",
    LegalActsRelated: [{ Year: 2026, Position: 1099, LegalActType: "Rozstrzygnięcie nadzorcze", ActDate: "2026-02-25T00:00:00", Description: "DZ. URZ. WOJ. 2026.1099" }] }] }));
  assert.deepStrictEqual(p[0], { relacja: "Ma rozstrzygnięcie nadzorcze (nieważność w części)", rok: 2026, pozycja: 1099, rodzaj: "Rozstrzygnięcie nadzorcze", data_aktu: "2026-02-25", opis: "DZ. URZ. WOJ. 2026.1099" });
  console.log("OK: powiązania z rejestru; kierunek z opisu (Description), nie z RelationType"); }

{ const t = "Uchwała\n§ 1. Stawki:\n1) od gruntów 1,49 zł\n§ 2. Traci moc uchwała.\n§ 3. Wchodzi w życie.";
  assert.strictEqual(fragment(t, "§ 1"), "§ 1. Stawki:\n1) od gruntów 1,49 zł");
  assert.match(fragment(t, "traci moc"), /Traci moc/); assert.strictEqual(fragment(t, "§ 9"), null);
  console.log("OK: fragment = cała jednostka § do następnej albo okno wokół frazy"); }
console.log("\nWSZYSTKIE TESTY dzu PRZESZŁY");
