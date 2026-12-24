// REBIRTH — program gry: wyciąganie wartości z krótkich odpowiedzi bazy (JSON). Sprawdza je też esp32/symulacja.
#pragma once
#include "gra.h"

// wartość pola najwyższego poziomu: "pole": … (liczba albo tekst); wystarcza do krótkich odpowiedzi tej bazy
int64_t jLiczba(const String& s, const char* pole) { int i = s.indexOf(String("\"") + pole + "\":"); return i < 0 ? 0 : strtoll(s.c_str() + i + strlen(pole) + 3, nullptr, 10); }
void jTekst(const String& s, const char* pole, char* out, int n) {
  out[0] = 0; int i = s.indexOf(String("\"") + pole + "\":\""); if (i < 0) return; i += strlen(pole) + 4;
  int k = 0; while (i < (int)s.length() && s[i] != '"' && k < n - 1) out[k++] = s[i++]; out[k] = 0;
}
uint32_t jKroki(const String& s) {
  uint32_t m = 0;
  for (int i = 0; i < N_KROKOW; i++) {
    int a = s.indexOf(String("\"") + KLUCZ[i] + "\":{"); if (a < 0) continue;
    int z = s.indexOf('}', a), r = s.indexOf("\"status\":\"solved\"", a); if (r >= 0 && r < z) m |= B_(i);
  }
  return m;
}

