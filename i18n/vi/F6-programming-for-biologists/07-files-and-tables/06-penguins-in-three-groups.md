---
title: Chim cánh cụt chia ba nhóm
source: content/F6-programming-for-biologists/07-files-and-tables/06-penguins-in-three-groups.md
source_hash: "0416cf36"
translator: agent:f6-ch07
reviewed_by: ""
---

Ba loài chim cánh cụt sinh sản gần trạm Palmer. Chim cánh cụt Adélie có đầu đen và một vòng trắng quanh mắt. Chim cánh cụt quai mũ (*Pygoscelis antarcticus*) có một đường đen mảnh dưới cằm. Chim cánh cụt Gentoo có một mảng trắng phía trên mắt và một chiếc mỏ sáng màu. Loài nào nặng nhất, và nặng hơn bao nhiêu?

Bạn đã có kết quả rồi. Hãy nhìn lại ba dòng cuối của nó: `Adelie` 3700,7 g, `Chinstrap` 3733,1 g, `Gentoo` 5076,0 g.

## Ba tổng trong hai *map*

Nếu làm tay, bạn lấy một tờ giấy có ba cột, mỗi loài một cột. Bạn đi dọc danh sách chim, viết mỗi khối lượng vào cột của loài, và cuối cùng thì cộng lại. Chương trình giữ hai *map* thay cho tờ giấy, một *map* giữ tổng đến lúc này và một *map* giữ số chim đến lúc này:

```go file=examples/F6/c07penguins/main.go region=mean-by
// meanBy gives the mean body mass of each species.
func meanBy(birds []penguin) map[string]float64 {
    sum := map[string]float64{}
    n := map[string]int{}
    for _, bird := range birds {
        sum[bird.species] += bird.mass
        n[bird.species]++
    }
    means := map[string]float64{}
    for species := range sum {
        means[species] = sum[species] / float64(n[species])
    }
    return means
}
```

Hãy đi theo bốn con chim: một con Adélie 3 750 g, một con Gentoo 5 000 g, một con Adélie 3 250 g và một con Gentoo 5 200 g.

| Con chim | `sum` sau đó | `n` sau đó |
| --- | --- | --- |
| Adelie, 3750 | Adelie 3750 | Adelie 1 |
| Gentoo, 5000 | Adelie 3750, Gentoo 5000 | Adelie 1, Gentoo 1 |
| Adelie, 3250 | Adelie 7000, Gentoo 5000 | Adelie 2, Gentoo 1 |
| Gentoo, 5200 | Adelie 7000, Gentoo 10200 | Adelie 2, Gentoo 2 |

Các trung bình là 7 000 / 2 = 3 500 g và 10 200 / 2 = 5 100 g. Con Adélie đầu tiên gặp một *map* chưa có tên "Adelie". Khi đó *map* cho 0, và 0 + 3 750 là đúng. Số không từng là cái bẫy, ở đây lại giúp ta.

`main` in các loài theo một danh sách cố định và không lặp qua *map*. Một vòng lặp qua *map* lấy các tên theo một thứ tự có thể đổi từ lần chạy này sang lần chạy khác, như bạn đã thấy ở Chương 5.

::: check chk:f6-07-one-line
Hãy đổi một dòng của `meanBy` để nó cho chiều dài cánh chèo trung bình của mỗi loài. Đó là dòng nào, và ba con số sẽ vào khoảng bao nhiêu? Dùng @fig:f6-07-opening-plate để phỏng đoán.
:::

## Những con số nói gì

Tính trung bình, một con Gentoo nặng hơn một con quai mũ 1 343 g và nặng hơn một con Adélie 1 375 g. Giữa chim quai mũ và chim Adélie, chênh lệch là 32 g, chừng hai thìa nước. Những chênh lệch này có lớn không? Các số trung bình không cho biết. Hãy hỏi các con chim trong một loài trải rộng đến đâu, như ở Tập F4, Chương 7. @fig:f6-07-three-groups cho thấy từng con chim.

::: figure fig:f6-07-three-groups {fig=f6-07-three-groups width=1 alt="Khối lượng cơ thể từ 2 500 đến 6 500 g, mỗi con chim một kí hiệu. Trung bình của 151 con Adélie là 3 701 g, của 68 con quai mũ là 3 733 g và của 123 con Gentoo là 5 076 g. Hai hàng trên nằm trên cùng một khoảng, còn hàng của chim Gentoo nằm lệch về bên phải."}
342 con chim mà chương trình đã giữ lại. Mỗi kí hiệu là một con chim, và vạch trong mỗi hàng là số trung bình. Dữ liệu về chim cánh cụt ở quần đảo Palmer [@horst2020].
:::

Con Gentoo nhẹ nhất nặng 3 950 g, hơn cả trung bình của hai loài kia. Hàng của chim Adélie và hàng của chim quai mũ nằm chồng lên nhau. Giữa hai loài này, khối lượng không cho bạn biết tên loài.

Những điều bảng không nói cũng phải được nêu ở đây. Các con chim bị bắt khi tổ của chúng có một quả trứng, và các tác giả nhắc rằng khối lượng cơ thể thay đổi trong một năm [@gorman2014]. Và 342 con chim ở ba hòn đảo không phải là toàn bộ chim cánh cụt của Nam Cực.

## Tự tay làm sạch một bảng

::: lab lab:f6-07-clean-the-penguins (Làm sạch bảng chim cánh cụt) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Câu hỏi.* Chương trình của chương này bắt được những lỗi nào của một bảng, và những lỗi nào đi lọt qua nó?

*Dự đoán của bạn.* Hãy xem bảng tám con chim ở dưới các bước trước khi chạy bất cứ thứ gì. Với từng con trong tám con, viết ra: được giữ hay bị bỏ ra, và như thế là đúng hay sai.

::: safety
Hoạt động này chỉ cần màn hình và bàn phím, không có gì nguy hiểm. Chỉ có tệp là gặp rủi ro: hãy làm việc trong một thư mục mới, và giữ thêm tệp gốc ở một chỗ khác.
:::

*Bạn cần có.* Một máy tính có Go, chương trình `c07penguins` của chương này gồm hai tệp, tệp `penguins-raw.csv` trong thư mục `data/F6/penguins/extract` của bộ sách này, và một cây bút chì.

*Các bước.*

1. Chạy chương trình trên bảng gốc. So hai ghi chú với dòng 5 và dòng 273 của tệp.
2. Gõ tám con chim dưới đây vào một tệp `messy.csv`, dưới một dòng tiêu đề có ba cái tên của quy tắc 1. Viết tên loài đầy đủ như trong bảng gốc, ví dụ `Gentoo penguin (Pygoscelis papua)`. Chỉ dòng 4 là khác: ở đó hãy viết `Adelie penguin` với chữ p thường. Ô `217,5` cần có dấu ngoặc kép. Đây là một ví dụ với những con số bịa ra.
3. Chạy `go run . messy.csv` rồi đọc các ghi chú và các số trung bình.
4. Viết quy tắc 5 ra giấy: chiều dài cánh chèo và khối lượng nhỏ nhất, lớn nhất mà bạn tin được ở một con chim cánh cụt trưởng thành thuộc các loài này. Ghi rõ các giới hạn của bạn lấy từ đâu.
5. Đưa quy tắc 5 vào `toPenguin`, làm bước kiểm tra cuối cùng với thông báo riêng. Chạy lại cả hai bảng.

| Dòng | Loài | Cánh chèo | Khối lượng | Bạn đoán | Lần chạy đầu | Có quy tắc 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | Adelie | 181 | 3750 | | | |
| 3 | Adelie | 186 | 37500 | | | |
| 4 | Adelie, p thường | 195 | 3250 | | | |
| 5 | Gentoo | 217 | -999 | | | |
| 6 | Gentoo | 217,5 | 5200 | | | |
| 7 | Gentoo | 219 | NaN | | | |
| 8 | Gentoo | 221 | 5300 | | | |
| 9 | Gentoo | 221 | 5300 | | | |

*Phân tích.* Chương trình đầu tiên bắt được bao nhiêu lỗi? Hãy nhìn ba số trung bình mà nó in ra. Số nào cho thấy ngay là có gì đó sai, số nào là `0.0`, và vì sao? Quy tắc 5 có thay đổi gì với bảng gốc không? Không nên có: nếu có, các giới hạn của bạn đang vứt bỏ những con chim thật.

*Điều gì có thể sai.* Các giới hạn của bạn có thể lấy từ chính cái bảng mà chúng kiểm tra. Khi đó chúng chỉ nói rằng bảng khớp với chính nó. Một giới hạn lấy từ sách về chim thì tốt hơn. Và có một lỗi lọt qua mọi quy tắc thuộc loại này. Hãy tìm nó trước khi xem lời giải.

*Dọn dẹp.* Xoá `messy.csv` và `means.txt`, để sau này không ai tưởng những con chim bịa là chim thật.

*Tiếp theo.* Nhờ ai đó giấu thêm một lỗi vào bảng, thuộc một loại chưa có ở đó. Chương trình của bạn có tìm ra không?
:::

Phần bài tập trở lại với bảng này, trong bài về những lỗi đi lọt.
