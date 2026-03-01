// 1. Token aus Argument holen
$token = $argv[1];

// 2. Udemy API aufrufen mit Pagination
$page = 1;
do {
    $response = curl($url, $headers["Authorization: Bearer $token"]);
    $courses[] = $response->results;
    $page++;
} while ($page <= $totalPages);

// 3. Excel generieren mit phpspreadsheet
$spreadsheet = new Spreadsheet();
$sheet->setCellValue('A1', 'Title');
// ... alle Kurse eintragen

// 4. In /out/ schreiben
$writer->save('/out/courses-list_' . time() . '.xlsx');
```

Also klassisches **CLI Script Pattern:**
```
Input (Token) → API calls → Daten verarbeiten → File ausgeben