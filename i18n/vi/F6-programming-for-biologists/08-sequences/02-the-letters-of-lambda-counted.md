---
title: Đếm các chữ cái của lambda
source: content/F6-programming-for-biologists/08-sequences/02-the-letters-of-lambda-counted.md
source_hash: "9c494677"
translator: agent:f6-ch08
reviewed_by: ""
---

Nhiều năm trước khi có ai đọc được thứ tự của các base, người ta đã bẻ DNA của phage lambda thành từng mảnh và thấy rằng các mảnh không giống nhau. Năm 1968, Anna Skalka, Elizabeth Burgi và Alfred Hershey viết về cách bốn loại base phân bố dọc theo phân tử [@skalka1968]. Với các chữ cái trong một tệp, bạn có thể hỏi cùng câu hỏi ấy trong một buổi chiều mưa.

Con số cần nhìn là tỉ lệ của G và C. Trong phân tử, G và C giữ nhau chặt hơn A và T, nên một phần có nhiều G và C khó tách ra hơn. Chương 4, Hàm, đã viết `gcFraction` cho tỉ lệ này. Với cả hệ gene, nó cho 49,9 phần trăm.

Nếu nửa đầu chỉ có G và C còn nửa sau chỉ có A và T, tỉ lệ vẫn sẽ là một nửa. Vì thế ta cắt văn bản thành các cửa sổ, tức là những đoạn dài bằng nhau nằm cạnh nhau, và đếm riêng từng cửa sổ.

Làm bằng tay, hãy lấy `ATGCGATT` và một cửa sổ ba chữ cái. Các cửa sổ là `ATG`, `CGA` và `TT`. Chúng có 1, 2 và 0 chữ G hoặc C, nên các tỉ lệ là 33, 67 và 0 phần trăm. Cửa sổ cuối chỉ có hai chữ cái, và trong một chương trình nó gây rắc rối. Một lát cắt như `dna[6:9]` đòi một chữ cái không có ở đó, và chương trình dừng lại.

```go file=examples/F6/c08windows/main.go region=windows
const size = 5000
for start := 0; start < len(dna); start += size {
    end := min(start+size, len(dna))
    share, err := gcFraction(dna[start:end])
    if err != nil {
        log.Fatal(err)
    }
    bar := strings.Repeat("#", int(50*share))
    fmt.Printf("%5d  %5d  %.1f %s\n",
        start+1, end, 100*share, bar)
}
```

Bước của vòng lặp là `start += size`, nên ngón tay nhảy 5 000 chữ cái mỗi lần. `min(start+size, len(dna))` lấy số nhỏ hơn trong hai số, nên cửa sổ cuối kết thúc ở chỗ văn bản kết thúc. `strings.Repeat("#", n)` viết dấu `#` n lần. Ở đây mỗi dấu đại diện cho 2 phần trăm.

Sẽ có bao nhiêu dòng hiện ra, và cửa sổ cuối dài bao nhiêu?

```text file=examples/F6/c08windows/session.txt region=run
$ go run . lambda.fasta
first   last  G+C, percent
    1   5000  56.0 ###########################
 5001  10000  57.0 ############################
10001  15000  58.2 #############################
15001  20000  56.4 ############################
20001  25000  44.8 ######################
25001  30000  39.9 ###################
30001  35000  46.4 #######################
35001  40000  45.5 ######################
40001  45000  48.6 ########################
45001  48502  44.1 ######################
```

Có mười dòng, và cửa sổ cuối có 3 502 chữ cái. Các vị trí được đếm từ 1, như các nhà sinh học vẫn làm, nên chương trình in `start+1`.

Giờ hãy đọc các thanh. Bốn cửa sổ đầu nằm giữa 56 và 58 phần trăm. Rồi tỉ lệ giảm xuống, và nó ở giữa 39 và 49 phần trăm cho đến cuối. Hệ gene có hai phần với thói quen khác nhau. @fig:f6-08-base-content cho thấy điều đó với các cửa sổ 1 000 chữ cái, và dưới đường cong là chỗ nằm của các gene trong bản ghi.

::: figure fig:f6-08-base-content {fig=f6-08-base-content width=1 alt="Một biểu đồ đường nằm trên một bản đồ gene. Tỉ lệ G và C ở giữa 51 và 61 phần trăm cho đến chữ cái 22 000, rơi xuống 31 phần trăm gần chữ cái 23 500, rồi dao động giữa 35 và 53 phần trăm. Các ô trên bản đồ là gene của hai mạch, và những ô đến khoảng chữ cái 19 600 được ghi là đầu và đuôi."}
Tỉ lệ G và C dọc theo hệ gene của phage lambda, và 66 gene trong bản ghi của nó.
:::

Phần bên trái, đến khoảng chữ cái 19 600, chứa các gene cho đầu và đuôi. Các gene quyết định virus làm gì bên trong tế bào nằm ở bên phải. Vì sao hai phần lại khác nhau? Các phage đổi cho nhau những đoạn DNA khi hai phage gặp nhau trong một tế bào, và họ hàng của lambda trông như một tấm chăn ghép từ những mảnh có lịch sử khác nhau [@casjens2015]. Số đếm hợp với câu chuyện ấy, nhưng nó không chứng minh câu chuyện.

::: check chk:f6-08-window-size
Bạn đổi `size` thành 50. Điều gì tốt lên, và điều gì xấu đi? Hãy nhớ lại điều F4 nói về mẫu nhỏ.
:::

::: check chk:f6-08-two-parts
Cửa sổ đầu có 56,0 phần trăm. Bao nhiêu chữ cái của nó là G hoặc C?
:::
