---
title: Bài tập
source: content/F6-programming-for-biologists/08-sequences/exercises.md
source_hash: "a05d1137"
translator: agent:f6-ch08
reviewed_by: ""
---

Dữ liệu nằm trong các thư mục `lambda-genome` và `lambda-genes` của sách. "Chữ cái thứ" được đếm từ 1, và "chỉ số" từ 0.

::: exercise exr:f6-08-fasta-by-hand {level=1 kind=context}
Một tệp có bốn dòng sau: `>end of a phage`, `GGGCG`, `GCGAC`, `CT`.

1. Hai văn bản mà `readFasta` trả về là gì?
2. Tệp có bao nhiêu kí tự, tính cả các dấu kết thúc dòng?
3. Nếu tìm trong từng dòng riêng rẽ, bạn sẽ bỏ sót những mẩu ba chữ cái nào của trình tự?
:::

::: exercise exr:f6-08-other-strand-by-hand {level=1 kind=computation}
Hãy viết trình tự bổ sung đảo ngược của `ATGCCGTAA`. Mạch kia có những codon nào trong khung thứ nhất của nó? Trong số đó có codon mở đầu hay codon dừng nào không?
:::

::: exercise exr:f6-08-step-of-one {level=1 kind=computation}
Một sinh viên viết chương trình để in ra các codon của một gene ngắn.

```go file=examples/F6/c08step/main.go region=program
dna := "ATGGCTTGGTAA"
for i := 0; i+3 <= len(dna); i++ {
    fmt.Print(dna[i:i+3], " ")
}
```

1. Hãy đoán trước đầu ra.
2. Chỉ một thay đổi nào sẽ cho ra các codon?
3. Đầu ra của chương trình sai có ích gì không?
:::

::: exercise exr:f6-08-three-frames-by-hand {level=1 kind=computation}
Hãy dịch `ATGGCTTGGTAA` trong ba khung của nó, dùng bánh xe ở @fig:f6-08-codon-wheel. Khung nào có thể là phần cuối của một gene?
:::

::: exercise exr:f6-08-read-the-windows {level=1 kind=data}
Hãy dùng đầu ra của `c08windows` trong @sec:the-letters-of-lambda-counted.

1. Cửa sổ nào có tỉ lệ G và C thấp nhất, và bao nhiêu chữ cái của nó là A hoặc T?
2. Dòng đầu tiên có bao nhiêu dấu `#`, và vì sao không thêm một dấu nữa?
3. Hãy lấy trung bình thường của mười tỉ lệ phần trăm. Vì sao nó không phải là tỉ lệ của cả hệ gene, và chênh lệch có lớn không?
:::

::: exercise exr:f6-08-four-replacements {level=2 kind=context}
Một đồng nghiệp viết phép lấy bổ sung mà không dùng vòng lặp. `strings.ReplaceAll(s, "A", "T")` trả về văn bản `s` với mỗi chữ A đã đổi thành T.

```go file=examples/F6/c08replace/main.go region=program
dna := "ATGCA"
dna = strings.ReplaceAll(dna, "A", "T")
dna = strings.ReplaceAll(dna, "T", "A")
dna = strings.ReplaceAll(dna, "C", "G")
dna = strings.ReplaceAll(dna, "G", "C")
```

Hãy đoán trước đầu ra, từng dòng một. Điều gì đã hỏng, và bạn có thể sửa nó bằng chính công cụ ấy như thế nào?
:::

::: exercise exr:f6-08-how-many-texts {level=2 kind=derivation}
Một protein có các amino acid $a_1, a_2, \dots, a_n$. Amino acid $a_i$ có $c_i$ codon.

1. Hãy cho công thức tính số văn bản DNA viết ra protein này rồi đến một codon dừng. Hãy nói vì sao bạn được phép nhân.
2. Hãy dùng nó cho `MGK`, phần đầu của protein của *J*. G có 4 codon và K có 2.
:::

::: exercise exr:f6-08-scissors {level=2 kind=data}
Enzyme EcoRI từ *Escherichia coli* cắt DNA tại mỗi chỗ `GAATTC`, ngay sau chữ G. Phage lambda là một mẫu thử quen thuộc cho nó [@halford1980].

1. Vì sao chỉ cần tìm trên mạch của tệp?
2. Hãy viết một chương trình in ra độ dài các mảnh. Có bao nhiêu mảnh, và tổng của chúng có khớp không?
3. Trong một văn bản mà bốn chữ cái thường gặp như nhau, bạn chờ đợi bao nhiêu chỗ cắt?
:::

::: exercise exr:f6-08-same-from-both-ends {level=2 kind=derivation}
Trình tự `GAATTC` bằng đúng trình tự bổ sung đảo ngược của chính nó. Hãy chứng minh rằng một trình tự có tính chất này có số chữ cái chẵn. Sau đó hãy nói có bao nhiêu trình tự như thế gồm 6 chữ cái.
:::

::: exercise exr:f6-08-we-found-67-genes {level=2 kind=context}
Một báo cáo viết: "Chương trình của chúng tôi tìm thấy 67 gene trong phage lambda, nhiều hơn một gene so với 66 gene đã biết." Hãy viết ba câu gửi tác giả. Hãy dùng ít nhất hai con số của @sec:open-frames-in-a-virus.
:::

::: exercise exr:f6-08-read-a-stranger {level=2 kind=context}
Bạn tìm thấy hàm này, không có chú thích, trong thư mục của một đồng nghiệp.

```go file=examples/F6/c08stranger/main.go region=program
func f(s string) int {
    n := 0
    for k := 1; k < len(s); k++ {
        if s[k-1] == 'C' && s[k] == 'G' {
            n++
        }
    }
    return n
}
```

1. Hãy theo dõi nó trên giấy với `ATGCGC`. Nó trả về gì?
2. Nó đếm cái gì, nói theo lời một nhà sinh học?
3. Hãy cho nó một cái tên tốt hơn và một dòng chú thích. Số đếm cho mạch kia có khác không?
:::

::: exercise exr:f6-08-two-genes-one-piece {level=2 kind=data}
Bảng `genes.csv` có các hàng sau, tất cả đều trên mạch của tệp: `nu1` từ chữ cái thứ 191 đến 736, `A` từ 711 đến 2636, `C` từ 4418 đến 5737, và `nu3` từ 5132 đến 5737.

1. `nu1` và `A` có chung bao nhiêu chữ cái? Chúng có được đọc trong cùng một khung không?
2. Hãy trả lời cũng những câu hỏi ấy cho `C` và `nu3`. Protein của chúng giống nhau ở chỗ nào?
3. Vì sao chương trình của ta chỉ báo cáo một khung mở cho cả `C` và `nu3`?
:::

::: exercise exr:f6-08-another-start {level=3 kind=data}
Trong 66 gene của bản ghi, 58 gene bắt đầu bằng ATG và 8 gene bằng GTG. Hãy sửa `openFrames` để một khung cũng có thể mở ra ở GTG. So sánh bốn trường hợp: có và không có GTG, với giới hạn 50 và 100 codon. Bạn được thêm bao nhiêu gene, và phải trả giá bằng bao nhiêu khung giả?
:::

::: exercise exr:f6-08-two-in-one-file {level=3 kind=context}
Nhiều tệp FASTA chứa hơn một trình tự, mỗi trình tự có dòng riêng bắt đầu bằng `>`. `readFasta` của ta làm gì với một tệp như thế? Hãy viết một hàm `readMany` trả về một slice gồm các struct có một cái tên và các chữ cái. Hãy quyết định nó làm gì với những chữ cái đứng trước cái tên đầu tiên.
:::

::: exercise exr:f6-08-taste-of-a-gene {level=3 kind=data}
Amino acid leucine có sáu codon. Hãy đếm xem gene *J*, từ chữ cái thứ 15 505 đến 18 903, dùng mỗi codon ấy bao nhiêu lần. Sau đó dùng các số đếm để giải thích vì sao mạch kia có ít codon dừng đến thế ở đó. Bạn phải đếm thêm hai codon nào khác để có lời giải thích đầy đủ?
:::
