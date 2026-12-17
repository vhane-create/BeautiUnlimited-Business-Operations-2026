(Folder as text) as table =>
let
 Source = Csv.Document(File.Contents(Folder & "/Monthly.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
 Headers = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
 Typed = Table.TransformColumnTypes(Headers,List.Transform(List.Skip(Table.ColumnNames(Headers),4),each {_,type number}),"en-US"),
 Keyed = Table.AddColumn(Typed,"SitePeriod",each [Site]&"-"&[Period],type text),
 Checked = if Table.RowCount(Table.Distinct(Keyed,{"SitePeriod"}))=Table.RowCount(Keyed) then Keyed else error "Duplicate site period"
in Checked
