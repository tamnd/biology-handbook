---
title: Mỗi lần ba chữ cái
source: content/F6-programming-for-biologists/08-sequences/04-three-letters-at-a-time.md
source_hash: "fb7d27d1"
translator: agent:f6-ch08
reviewed_by: ""
---

Một trò chơi chữ: hãy đọc `THEFATCATSATANDATE` theo từng nhóm ba chữ, từ chữ cái đầu tiên. Bạn được một câu tiếng Anh, THE FAT CAT SAT AND ATE (con mèo béo ngồi và ăn). Bắt đầu từ chữ thứ hai, bạn được HEF ATC ATS ATA NDA. DNA cũng không có dấu cách. Năm 1961, Francis Crick, Sydney Brenner và các cộng sự thêm và bớt từng base trong một gene của một phage khác. Thêm một base thì thông điệp hỏng, còn thêm ba base thì nó thường lại đúng. Vì thế họ kết luận rằng thông điệp được đọc mỗi lần ba chữ cái từ một chỗ bắt đầu cố định [@crick1961].

Một cách cắt một mạch thành các nhóm ba chữ là một **khung đọc**. Trên một mạch có ba khung, vì bắt đầu ở chữ cái thứ tư cho các vết cắt giống hệt như bắt đầu ở chữ thứ nhất. Mạch kia có thêm ba khung nữa. @fig:f6-08-three-frames cho thấy những chữ cái đầu của gene *J*, gene giữ bản kế hoạch của đầu mút của đuôi, được cắt theo ba cách.

::: figure fig:f6-08-three-frames {fig=f6-08-three-frames width=1 alt="Cùng mười lăm chữ cái DNA trong ba hàng. Ở khung một, các vết cắt là ATG GGT AAA GGA AGC, với các chữ M G K G S. Ở khung hai là TGG GTA AAG GAA, với W V K E. Ở khung ba là GGG TAA AGG AAG, với G, một dấu dừng, R và K."}
Một văn bản, ba khung. Trong tế bào chỉ một khung được đọc thành protein. Dấu sao đại diện cho một codon có nghĩa là dừng.
:::

## Bảng các codon

Mỗi vị trí trong ba vị trí của một codon có thể chứa bốn chữ cái, nên có $4 \times 4 \times 4 = 64$ codon. Trong đó 61 codon đại diện cho một amino acid và 3 codon có nghĩa là dừng: TAA, TAG và TGA. Mỗi amino acid có một chữ cái, và ATG đại diện cho M, methionine, cũng là mắt xích đầu tiên thường gặp của một protein. Trong hình vẽ, bảng này thường là một bánh xe, như ở bên trái của @fig:f6-08-codon-wheel. Trong một chương trình, nó là một map từ một codon đến nghĩa của codon ấy.

::: figure fig:f6-08-codon-wheel {fig=f6-08-codon-wheel width=1 alt="Bên trái là một bánh xe có bốn vòng. Từ trong ra ngoài, chúng cho chữ cái thứ nhất, thứ hai và thứ ba của một codon, rồi chữ cái của amino acid, hoặc một dấu sao cho dừng. Con đường A, T, G đến chữ M được đánh dấu. Bên phải là một tấm thẻ tên là table, với các hàng như ATG M và TAA dấu sao."}
Mã di truyền dưới dạng bánh xe và dưới dạng map. Trên bánh xe, hãy bắt đầu ở giữa và đi ra ngoài: chữ cái thứ nhất, thứ hai và thứ ba, rồi đến nghĩa. Trong map, chương trình hỏi `table["ATG"]` và nhận được `'M'`.
:::

Trong 64 dòng gõ tay, một chỗ gõ nhầm sẽ khó thấy. Chương trình dưới đây chỉ chứa 64 nghĩa, theo thứ tự của bánh xe, và ba vòng lặp lồng nhau tạo ra các codon theo đúng thứ tự ấy. Vòng lặp trong cùng chạy nhanh nhất, nên các codon đầu tiên là TTT, TTC, TTA, TTG và TCT.

```go file=examples/F6/c08codons/codon.go region=table
// meanings holds one letter for each of the 64 codons, in the
// order TTT, TTC, TTA, TTG, TCT and so on. The star is a stop.
const meanings = "FFLLSSSSYY**CC*W" +
    "LLLLPPPPHHQQRRRR" +
    "IIIMTTTTNNKKSSRR" +
    "VVVVAAAADDEEGGGG"

// codonTable builds the map from a codon to its meaning.
func codonTable() map[string]byte {
    table := make(map[string]byte)
    letters := []string{"T", "C", "A", "G"}
    for _, first := range letters {
        for _, second := range letters {
            for _, third := range letters {
                codon := first + second + third
                table[codon] = meanings[len(table)]
            }
        }
    }
    return table
}
```

Chỉ số `len(table)` là một mẹo nhỏ. Lúc đầu map rỗng, nên codon đầu tiên nhận nghĩa có chỉ số 0, codon tiếp theo nhận nghĩa có chỉ số 1, và cứ thế.

Giờ đến việc dịch. Ngón tay bắt đầu ở chỉ số 0 và nhảy mỗi lần ba chữ.

```go file=examples/F6/c08codons/codon.go region=translate
// translate reads dna in steps of three from its first letter and
// writes one letter for each codon, X for a codon it cannot read.
func translate(dna string, table map[string]byte) string {
    var protein strings.Builder
    for i := 0; i+3 <= len(dna); i += 3 {
        meaning, ok := table[dna[i:i+3]]
        if !ok {
            meaning = 'X'
        }
        protein.WriteByte(meaning)
    }
    return protein.String()
}
```

Điều kiện `i+3 <= len(dna)` dừng vòng lặp trước một phần thừa gồm một hoặc hai chữ cái. Câu hỏi `ok` có mặt ở đó cho một codon có chữ N, vốn không có trong bảng.

## Dòng đầu tiên của một protein

Bản ghi của phage nói rằng gene *J* bắt đầu ở chữ cái 15 505. Chương trình lấy 60 chữ cái từ đó và dịch chúng trong ba khung.

```go file=examples/F6/c08codons/main.go region=frames
for shift := range 3 {
    start := first - 1 + shift
    piece := dna[start : start+60]
    fmt.Printf("from letter %d: %s\n",
        start+1, translate(piece, table))
}
```

```text file=examples/F6/c08codons/session.txt region=run
$ go run . lambda.fasta 15505
from letter 15505: MGKGSSKGHTPREAKDNLKS
from letter 15506: WVKEAVRGIPRAKRRTT*SP
from letter 15507: G*RKQ*GAYPARSEGQPEVH
```

Dòng đầu tiên là chỗ bắt đầu của protein ở đầu mút của đuôi. Nó có 1 132 amino acid, và hai mươi amino acid đầu tiên trong bộ sưu tập protein công cộng chính là những chữ trên màn hình của bạn [@uniprotp03749]. Dòng thứ ba có hai dấu sao, nên không tế bào nào làm được một protein dài trong khung đó.

Hãy nhìn `first - 1 + shift`. Bản ghi đếm từ 1 còn Go đếm từ 0. Nếu bạn quên `- 1`, không có lỗi nào được báo. Bạn nhận được dòng thứ hai và tin rằng đó là dòng thứ nhất. Lệch một chữ cái là lỗi thường gặp nhất trong các chương trình về trình tự. Cách phòng là một đáp án biết trước: protein có bắt đầu bằng M không, và có dấu sao nào trước khi kết thúc không?

Chúng tôi đã kiểm tra bảng trên cả 66 gene của bản ghi, và nó cho đúng các protein ghi ở đó. Một ít sinh vật và các ti thể trong tế bào của bạn đọc vài codon theo cách khác [@barrell1979], nên hãy hỏi xem bảng nào dành cho trình tự của bạn.

::: simulation sim:f6-08-codons (Đưa gene vào, nhận protein ra) {sim=codons}
Chương trình `codons` đọc một gene ngắn của phage lambda, dài 201 chữ cái [@sanger1982]. Nó đi từ codon này sang codon kế tiếp và viết ra amino acid của từng codon. Kết quả là một protein có 66 amino acid, và codon cuối cùng là codon dừng. Chương trình cũng tạo trình tự bổ sung đảo ngược, rồi đọc cả hai mạch với độ lệch 0, 1 và 2 chữ cái. Năm cách đọc còn lại, mỗi cách có từ 1 đến 5 codon dừng, nên không cách nào mở từ đầu đến cuối. Chương trình in ra bảng 64 codon: 61 codon ứng với 20 amino acid và 3 codon là codon dừng. Gene này dùng 37 trong 64 codon. Lấy trình tự bổ sung đảo ngược hai lần thì được lại mạch ban đầu. Chương trình này không dùng đến ngẫu nhiên. Nó ghi các bảng vào `sims/F6/codons/out/`.

*Điều nó bỏ qua.* Tế bào không bắt đầu đọc từ chữ cái đầu tiên của một tệp. Nó cần những tín hiệu trong DNA cho biết gene bắt đầu ở đâu. Chương trình chỉ biết bảng mã chuẩn, còn một số sinh vật đọc vài codon theo cách khác.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F6/codons -change 4T`. Bây giờ chữ cái thứ 4 là T, codon thứ hai GAA đã thành TAA, và protein kết thúc sau 1 amino acid. Với `-change 6G`, codon ấy thành GAG và protein không đổi. Sau đó hãy chạy với `-lose 10`, để chữ cái thứ 10 mất đi. Trước hết hãy nói những amino acid nào vẫn như cũ.
:::

## Có đi ngược lại được không?

Nếu một protein bắt đầu bằng `MGK`, những chữ cái nào đã viết ra nó? Với G, bánh xe đưa ra GGT, GGC, GGA và GGG. Không thể khác được.

::: proposition prop:f6-08-code-not-injective (Hai codon cùng một nghĩa)
Một bảng cho mỗi codon trong 64 codon một trong 21 nghĩa, gồm 20 amino acid và dừng. Khi đó ít nhất hai codon khác nhau có cùng một nghĩa. Vì thế một hàng các nghĩa không phải lúc nào cũng cho biết những codon nào đã viết ra nó.
:::

::: proof
Đặt 21 chiếc hộp lên bàn, mỗi nghĩa một hộp, và thả từng codon trong 64 codon vào hộp mang nghĩa của nó. Nếu mỗi hộp chứa nhiều nhất một codon thì có nhiều nhất 21 codon. Có 64 codon, nên ít nhất một hộp chứa hai codon trở lên. Các codon trong hộp này khác nhau và có cùng một nghĩa, nên nghĩa này có thể được viết bằng codon nào trong số đó cũng được.
:::

Trong mã di truyền của sự sống, 61 codon chia nhau 20 amino acid. Vì thế một máy tính có thể đi từ DNA đến protein mà không chút nghi ngờ, và nó không thể đi ngược lại.

::: check chk:f6-08-three-frames
Hãy viết các codon của `ATGGCTTGGTAA` trong khung 2 và trong khung 3. Mỗi khung có bao nhiêu codon trọn vẹn?
:::

::: check chk:f6-08-ways-to-write
Có bao nhiêu văn bản DNA khác nhau cho protein `MW` rồi đến một codon dừng?
:::
