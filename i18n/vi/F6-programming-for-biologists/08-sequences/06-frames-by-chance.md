---
title: Khung đọc do ngẫu nhiên
source: content/F6-programming-for-biologists/08-sequences/06-frames-by-chance.md
source_hash: "b5bbc306"
translator: agent:f6-ch08
reviewed_by: ""
---

Hãy lấy một túi hạt cườm có bốn loại, mỗi loại nhiều như nhau, và rút từng hạt một để viết ra một văn bản. Các khung mở của nó dài bao nhiêu?

Trong 64 codon có 3 codon dừng, và trong văn bản này mọi codon đều thường gặp như nhau. Vì thế từ codon dừng này đến codon dừng kế tiếp trung bình có $64/3 \approx 21.3$ codon, codon cuối là codon dừng. Như thế là ngắn. Một hàng 100 codon không có codon dừng phải tránh được codon dừng một trăm lần liên tiếp.

::: example ex:f6-08-hundred-misses (Một trăm lần tránh được)
Xác suất để một codon không phải là codon dừng là $61/64$. Các codon của văn bản không phụ thuộc vào nhau, nên xác suất của một hàng 100 codon không có codon dừng là
$$ \left(\frac{61}{64}\right)^{100} \approx 0.0082, $$
tức là khoảng 1 trên 120. Với 200 codon, xác suất là bình phương của số này, khoảng 1 trên 15 000.
:::

Một trên 120 trông có vẻ nhỏ. Nhưng có hàng nghìn chỗ mà một khung có thể mở ra, nên sẽ có một số khung dài đến do ngẫu nhiên. Bao nhiêu?

## Xáo trộn con virus

Tập F4 có công cụ cho việc này, ở Chương 9. Để thấy ngẫu nhiên làm được gì, hãy phá huỷ thứ mà bạn đang tìm, giữ nguyên mọi thứ khác, và đo lại. Ở đây ta xáo trộn các chữ cái của hệ gene. Số lượng A, C, G và T vẫn như cũ, còn mọi thông điệp thì mất. Ta làm việc đó nhiều lần, và mỗi lần đếm các khung mở dài. Đây là một [[null-distribution|phân bố của giả thuyết không]], như với các nhãn của một thí nghiệm.

Chương trình biến văn bản thành một `[]byte` để các chữ cái đổi chỗ được. Gói `math/rand/v2` sẽ đến ở Chương 11, Xúc xắc. Lúc này một câu là đủ: `random.Shuffle` đi qua cả hàng và đổi chỗ các chữ cái một cách ngẫu nhiên, và hàm nằm trong cặp ngoặc của nó nói cách đổi chỗ hai chữ.

```go file=examples/F6/c08chance/main.go region=shuffle
random.Shuffle(len(letters), func(i, j int) {
    letters[i], letters[j] = letters[j], letters[i]
})
```

Sau mỗi lần xáo trộn, chương trình đếm các khung mở trong cả sáu cách đọc. Cột "shuffled" (đã xáo trộn) là trung bình của một nghìn lần xáo trộn.

```text file=examples/F6/c08chance/session.txt region=run
$ go run . lambda.fasta
1000 shuffles, seed 8
codons  lambda  shuffled
    50     186    106.86
   100      67      9.55
   150      42      0.88
   200      30      0.08
   300      12      0.00
```

Hãy đọc dòng của 100 codon. Phage có 67 khung, và một phage bị xáo trộn có trung bình từ 9 đến 10 khung. Vậy giới hạn 100 codon để lọt một số khung ngẫu nhiên, còn phần lớn trong 67 khung cần một cách giải thích khác. Ở 200 codon, phage có 30 khung, và ngẫu nhiên cho một khung trong khoảng mười hai lần xáo trộn. Ở 50 codon, ngẫu nhiên cho hơn một nửa những gì bạn thấy. @fig:f6-08-chance-lengths vẽ hai cột ấy cho mọi giới hạn.

::: figure fig:f6-08-chance-lengths {fig=f6-08-chance-lengths width=0.9 alt="Một biểu đồ của số khung mở, trên một thang luỹ thừa của mười, theo giới hạn từ 0 đến 600 codon. Các chấm của hệ gene bị xáo trộn đi xuống theo một đường gần như thẳng, từ khoảng 1 100 ở số không, qua 10 ở 100 codon, đến 0,001 ở 280. Các chấm của phage bắt đầu giống như vậy rồi rẽ lên phía trên."}
Có bao nhiêu khung mở dài ít nhất chừng ấy, trong phage và trong các chữ cái bị xáo trộn của nó. Mỗi bậc đi lên trên thang là nhiều gấp mười lần.
:::

Phage rời đường của các chấm bị xáo trộn ở giữa 40 và 60 codon. Bên phải chỗ đó, có thứ gì khác ngoài ngẫu nhiên đang ngăn các codon dừng.

::: simulation sim:f6-08-frames (Ngẫu nhiên đi được bao xa mà không gặp codon dừng) {sim=frames}
Chương trình `frames` viết DNA một cách ngẫu nhiên, với bốn base thường gặp như nhau. Trước tiên nó bắt đầu đọc 10 000 lần và đếm số codon cho đến hết codon dừng đầu tiên. Số trung bình là 21,54, còn giá trị chính xác là $64/3$, khoảng 21,33. Chỉ 98 trong 10 000 lần đọc không gặp codon dừng nào trong 100 codon đầu. Sau đó chương trình viết 100 mạch ngẫu nhiên, mỗi mạch 48 502 chữ cái, dài bằng hệ gene của phage lambda, và tìm khung đọc mở trong cả sáu cách đọc. Mạch đầu tiên có 14 khung mở dài từ 100 codon trở lên. Trung bình của 100 mạch là 9,86, còn trung bình chính xác là 9,74. Khung mở từ 200 codon trở lên thì hiếm. Trung bình chính xác là 0,08 khung trong một mạch, nên bạn phải tìm trong khoảng 13 mạch mới gặp một khung. Phage thật có 67 khung mở từ 100 codon trở lên, và khung dài nhất có 1 132 codon. Chương trình ghi các bảng vào `sims/F6/frames/out/`.

*Điều nó bỏ qua.* Trong DNA thật, mỗi chữ cái phụ thuộc vào các chữ bên cạnh, và tỉ lệ G và C thay đổi dọc theo hệ gene. Một mạch ngẫu nhiên không có gene, nên cũng không có những khung mở chỉ là cái bóng của một gene trên mạch kia.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F6/frames -gc 30`, cho DNA có 30 chữ cái G hoặc C trong 100 chữ cái. Codon dừng đầu tiên giờ đến sau trung bình 12,71 codon, và trung bình chính xác là 0,39 khung mở từ 100 codon trở lên trong một mạch. Sau đó hãy chạy với `-gc 70`. Trước hết hãy nói giới hạn 100 codon có còn tốt để tìm gene không.
:::

## Điều mà phép xáo trộn không nói được

Hãy nhớ lại khung 564 codon ở phía sai của gene *J*. Trong một nghìn lần xáo trộn không có gì đến gần nó, nên nó không phải là sản phẩm của các chữ cái xếp theo thứ tự ngẫu nhiên. Vậy mà nó vẫn không phải là một gene trong bản ghi. Phép xáo trộn kiểm tra một cách giải thích, "các chữ cái đứng theo thứ tự ngẫu nhiên", và nó nói không.

Vậy điều gì sẽ làm bạn tin rằng một khung mở là một gene? Nhiều loại bằng chứng hơn một:

- một chỗ gần điểm bắt đầu mà ribosome, cỗ máy lắp ráp protein, có thể bám vào;
- thói quen chọn codon của loài, điều mà các chương trình tìm gene học từ những gene đã biết [@delcher1999];
- một họ hàng có protein gần giống hệt, vì tiến hoá giữ lại những gì được dùng;
- chính tế bào: một phương pháp đọc những gì đang nằm trong ribosome đã tìm thấy gần như mọi gene đã biết của phage, và thêm 55 đoạn mà chưa ai ghi vào danh sách [@liu2013].

Cái tên trung thực cho 67 khung của ta là một danh sách ứng viên.

::: lab lab:f6-08-lambda-genome (Bản đồ một virus trên một dải giấy) {kind=data data=lambda-genome hazard=0 minutes=60 people=none}
*Câu hỏi.* Từ các chữ cái, bạn có thấy được hệ gene của phage lambda thay đổi thói quen ở đâu không, và bạn sẽ đặt cược vào những khung mở nào?

*Dự đoán của bạn.* Nửa bên trái có tỉ lệ G và C gần 55 phần trăm, nửa bên phải gần 45. Ở nửa nào bạn chờ đợi có nhiều codon dừng hơn, và do đó các khung mở ngắn hơn? Các codon dừng là TAA, TAG và TGA.

::: safety
Không có nguy hiểm nào ngoài giấy, kéo và màn hình. Hãy để kéo xa tầm tay trẻ nhỏ.
:::

*Bạn cần.* Hai chương trình `c08windows` và `c08frames`, một dải giấy dài 50 cm, một cái thước và hai cây bút.

*Các bước.*

1. Kẻ một đường dài 48,5 cm. Một xentimét là 1 000 chữ cái. Đánh dấu mỗi 5 cm.
2. Đổi `size` trong `c08windows` thành 1 000. Vẽ tỉ lệ G và C thành một đường cong phía trên đường kẻ, với 1 mm cho mỗi phần trăm trên mức 30.
3. Cho `c08frames` in từng khung có ít nhất 200 codon: mạch, chữ cái đầu tiên và số codon. Với mạch kia, hãy đổi chỉ số thành số thứ tự của chữ cái trong tệp. Hàm `lastLetter` trong `c08genes` cho thấy cách làm.
4. Vẽ 30 khung thành các thanh, khung của mạch trong tệp ở trên đường kẻ và các khung khác ở dưới.
5. Khoanh tròn những khung mà bạn đặt cược. Hãy nêu lí do cho từng khung.
6. Đến lúc này mới mở `genes.csv` trong bộ dữ liệu `lambda-genes`, và đánh dấu các gene bằng cây bút thứ hai. Bao nhiêu vòng khoanh của bạn là gene?

*Điều có thể hỏng.* Một khung trên mạch kia rơi vào sai chỗ. Hãy kiểm tra phép đổi số bằng một trường hợp đã biết: gene chạy từ chữ cái 37 940 lùi về chữ cái 37 227 có 237 codon trước codon dừng của nó.

:::

::: check chk:f6-08-expected-by-chance
Trong một hệ gene bị xáo trộn, trung bình có khoảng 10 khung từ 100 codon trở lên, và trong phage có 67. Một người bạn cùng lớp nói: "Vậy 57 khung trong đó là gene." Câu ấy sai ở đâu?
:::

::: check chk:f6-08-more-stops
Một vi khuẩn có hệ gene với 70 phần trăm G và C. Codon dừng của nó sẽ thường gặp hơn hay ít gặp hơn so với một hệ gene có 50 phần trăm? Điều này làm gì với các khung mở dài do ngẫu nhiên?
:::
