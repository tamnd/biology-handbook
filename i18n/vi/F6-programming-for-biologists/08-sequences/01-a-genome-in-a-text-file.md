---
title: Một hệ gene trong một tệp văn bản
source: content/F6-programming-for-biologists/08-sequences/01-a-genome-in-a-text-file.md
source_hash: "b26dfc4d"
translator: agent:f6-ch08
reviewed_by: ""
---

Các chữ cái đại diện cho cái gì? Nửa trang là đủ.

DNA là một sợi dài. Dọc theo sợi là những phần nhỏ, phẳng, gọi là base, và có bốn loại: A, C, G và T. Một sợi cùng với các base của nó là một mạch. Trong tế bào, hai mạch nằm cạnh nhau, và các base của chúng chạm nhau thành từng cặp. Quy tắc bắt cặp rất chặt: A đứng đối diện T, và C đứng đối diện G [@watson1953]. Vì thế nếu biết một mạch thì bạn biết cả mạch kia. Hai đầu của một mạch khác nhau, và các nhà hoá học gọi chúng là 5' và 3' (đọc là "năm phẩy" và "ba phẩy"). Tế bào đọc một mạch từ đầu 5' đến đầu 3'. Hai mạch của một cặp chạy ngược chiều nhau, như hai bên của một con đường.

Một gene là một đoạn [[dna>|DNA]] nói cách làm ra một thứ gì đó, phần lớn là một protein. Protein cũng là một chuỗi, làm từ hai mươi loại mắt xích, gọi là các [[amino-acid>|amino acid]]. Tế bào đọc DNA của một [[gene>|gene]] như vậy theo từng nhóm ba base, và mỗi nhóm đại diện cho một amino acid hoặc cho từ "dừng". Một nhóm ba base là một codon, và bảng cho biết mỗi codon nghĩa là gì là [[genetic-code>|mã di truyền]]. @fig:f6-08-dna-in-one-picture kể cả câu chuyện trên một đoạn ngắn.

::: figure fig:f6-08-dna-in-one-picture {fig=f6-08-dna-in-one-picture width=1 alt="Hai hàng mười hai chữ cái. Hàng trên đọc là A T G G C T T G G T A A, từ đầu 5' của nó ở bên trái. Hàng dưới có chữ cặp đôi của từng chữ và chạy theo chiều ngược lại. Bốn dấu ngoặc đánh dấu các nhóm ba chữ, và các mũi tên dẫn từ đó đến ba hạt nối nhau, M, A và W, và đến chữ dừng."}
Mạch trên được đọc từ trái sang phải theo từng nhóm ba chữ. Ba codon cho ba amino acid, viết bằng các chữ M, A và W, và codon TAA nghĩa là dừng. Mạch dưới có các chữ cặp đôi và được đọc từ phải sang trái.
:::

Toàn bộ DNA của một sinh vật là hệ gene của nó. Ở đây ta chỉ giữ lại một điều: thứ tự của các base trên một mạch, viết từ 5' đến 3' thành một hàng chữ cái. Đó là **trình tự dưới dạng văn bản**, và mọi thứ trong chương này là làm việc với những văn bản như thế. Ngành trả lời các câu hỏi về sinh vật bằng những chương trình đọc trình tự và các bộ dữ liệu lớn khác là **tin sinh học**.

## Tệp dữ liệu

Lệnh `head -3` in ra ba dòng đầu của một tệp. Đây là ba dòng ấy cho hệ gene của phage.

```text file=examples/F6/c08lambda/session.txt region=head
$ head -3 lambda.fasta
>ENA|J02459|J02459.1 Escherichia phage Lambda, complete genome.
GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTTAAGGCGTTTCCG
TTCTTCTTCGTCATAACTTAATGTTTTTATTTAAAATACCCTCTGAAAAGAAAGGAAACG
```

Đây là **định dạng FASTA**: một dòng bắt đầu bằng dấu `>` và cho một cái tên, và sau nó là các chữ cái, trên bao nhiêu dòng tuỳ bạn. Tên của nó lấy từ một chương trình những năm 1980 đi tìm các trình tự giống nhau [@pearson1988], và nó lan rộng vì nó đơn giản [@cock2010]. Tệp này đến từ một kho lưu trữ công cộng, nơi J02459 là số bản ghi của nó.

Các chỗ xuống dòng không có nghĩa gì với con virus. Một codon có thể bắt đầu ở cuối một dòng và đi tiếp ở dòng sau. Vì thế việc đầu tiên là tách cái tên khỏi các chữ cái và nối các dòng thành một văn bản.

Hãy làm bằng tay với ba dòng ngắn, `>small`, `ATGC` và `GA`. Bạn nhìn dòng đầu, thấy dấu `>`, và giữ từ `small` làm tên. Bạn viết `ATGC` lên một tờ giấy, rồi viết `GA` ngay sau nó, không để khoảng trống. Tờ giấy giờ có `ATGCGA`, sáu chữ cái. Hàm dưới đây làm đúng như vậy.

```go file=examples/F6/c08lambda/fasta.go region=read
// readFasta reads a file that holds one sequence in FASTA format.
// It gives the name line and all the letters as one text.
func readFasta(file string) (name, dna string, err error) {
    f, err := os.Open(file)
    if err != nil {
        return "", "", err
    }
    defer f.Close()

    var letters strings.Builder
    lines := bufio.NewScanner(f)
    for lines.Scan() {
        line := lines.Text()
        if strings.HasPrefix(line, ">") {
            name = line[1:]
        } else {
            letters.WriteString(line)
        }
    }
    return name, letters.String(), lines.Err()
}
```

Phần lớn những dòng này bạn đã biết từ Chương 7, Tệp và bảng. `strings.HasPrefix(line, ">")` hỏi xem dòng có bắt đầu bằng dấu đó không, và `line[1:]` là dòng ấy bỏ đi dấu đầu. Tờ giấy thì mới. Nó là ô `letters`, một `strings.Builder`: một văn bản biết dài ra. `WriteString` thêm một mẩu vào cuối, và `String` trả lại tất cả những gì đã viết.

Sao không viết `dna = dna + line`? Trong Go một văn bản không bao giờ thay đổi, nên mỗi dấu `+` chép mọi chữ cái đã có sang một ô mới. Với 48 502 chữ cái bạn sẽ không nhận ra. Với ba tỉ chữ cái của hệ gene người thì có.

Chương trình chính gọi `readFasta`, in tên và độ dài, rồi đếm. Ô `others` bắt đầu với số tất cả các chữ cái và mất đi từng số đếm.

```go file=examples/F6/c08lambda/main.go region=count
others := len(dna)
for _, letter := range []string{"A", "C", "G", "T"} {
    n := strings.Count(dna, letter)
    others -= n
    fmt.Printf("%s %6d\n", letter, n)
}
fmt.Println("other signs:", others)
```

```text file=examples/F6/c08lambda/session.txt region=run
$ go run . lambda.fasta
ENA|J02459|J02459.1 Escherichia phage Lambda, complete genome.
letters: 48502
A  12334
C  11362
G  12820
T  11986
other signs: 0
```

Bốn số đếm cộng lại thành 48 502, đúng độ dài trong bài báo năm 1982. Dòng `other signs: 0` (số kí tự khác) cũng quan trọng như các số đếm. Trong nhiều tệp DNA bạn sẽ gặp chữ N, đại diện cho một base mà máy không đọc được, hoặc chữ thường, hoặc một dấu cách do ai đó gõ vào.

## Thừa một chữ A

Tệp là một văn bản, vậy sao không đọc nó thành một mẩu? Công cụ `os.ReadFile` cho mọi byte của một tệp, và `string(data)` biến chúng thành một văn bản. Chương trình `c08allsigns` làm như vậy. Nó in 49 375 cho độ dài và 12 335 cho chữ A.

Không có thông báo nào, và cả hai con số đều sai. Độ dài thừa 873: 63 kí tự của dòng tên và 810 dấu xuống dòng. Số chữ A sai một đơn vị, vì dòng tên bắt đầu bằng ENA. Sai một trong 12 334 thì không làm bạn nghi ngờ, còn một độ dài sai thì có. Vì thế hãy luôn so độ dài trước tiên.

::: check chk:f6-08-join
Một người bạn viết các chữ cái của mỗi dòng bằng `fmt.Fprintln`, hàm này thêm một dấu xuống dòng. Rồi người ấy tìm `ATG` trong văn bản mới. Việc tìm kiếm sẽ bỏ sót những chỗ nào?
:::

::: check chk:f6-08-lower-case
Một tệp có các chữ cái `acgt` thay cho `ACGT`. Các dòng cuối của chương trình của ta in gì cho tệp đó, và bạn sẽ sửa gì?
:::
