
$connStr = "Provider=Microsoft.Jet.OLEDB.4.0;Data Source=D:\GoldenShamela_v2\golden shamela\Books\7\3067.mdb;"
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()
$cmd = $conn.CreateCommand()
$cmd.CommandText = "SELECT id, part, page, nass FROM book WHERE page = 402 AND part = '1'"
$reader = $cmd.ExecuteReader()
if ($reader.Read()) {
    Write-Output $reader["nass"].ToString()
} else {
    Write-Output "Not found"
}
$conn.Close()
