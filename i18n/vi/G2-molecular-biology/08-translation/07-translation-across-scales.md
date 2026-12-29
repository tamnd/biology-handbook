---
title: Dịch mã qua các cỡ
source: content/G2-molecular-biology/08-translation/07-translation-across-scales.md
source_hash: "7f4e047c"
translator: agent:g2-ch08
reviewed_by: ""
---

Hãy quay các thứ trong một tế bào qua dung dịch đường, và vật nặng chạy xa hơn vật nhẹ. Đỉnh đầu tiên là các ribosome đơn lẻ. Những đỉnh kế tiếp là hai, ba, bốn, năm ribosome trên một mRNA. Thêm trước một chút enzyme cắt RNA, và chỉ còn lại đỉnh đầu tiên. Sợi giữ các ribosome kia với nhau chính là mRNA.

## Năm chiếc cùng một lúc

mRNA cho beta-globin có 628 base trước cái đuôi của nó, và 444 base trong đó là codon, kể cả codon dừng. Trong hồng cầu non của thỏ, phần lớn các mRNA cỡ này có năm ribosome ở trên, và phần lớn haemoglobin mới được tìm thấy trên những cụm như thế [@warner1963]. Vì sao lại có hơn một chiếc?

::: example ex:g2-08-five-at-a-time (Năm ribosome được lợi gì?)
Một ribosome cần 26 giây cho một chuỗi, nếu nó chạy với tốc độ đo được ở chuột. Mỗi lần một ribosome thì một mRNA cho một chuỗi trong 26 giây.

Với năm chiếc trải đều, cứ $26/5 = 5.2$ giây lại có một chiếc đến codon dừng. Trong một giờ là $3600/5.2 = 692$ chuỗi từ một mRNA, thay vì 138.

Chúng cần chỗ cho việc này. Mỗi chiếc có $444/5 = 89$ base cho riêng nó, và nó che khoảng 30.
:::

Một chuỗi không đợi hết mRNA mới gập lại. Phần đầu của nó chui ra khỏi tiểu phần lớn của ribosome qua một đường hầm, trong khi phần cuối chưa được làm. Một số chuỗi mở đầu bằng một quãng đưa cả ribosome đến [[endoplasmic-reticulum|lưới nội chất]].

## Từ một liên kết đến cả cơ thể

| Cỡ | Bạn thấy gì |
| --- | --- |
| một liên kết | một nitrogen tấn công một carbon, và chuỗi dài thêm một amino acid |
| một tRNA | \qty{7}{nm} từ codon đến amino acid |
| một ribosome | rộng \qty{25}{nm}; khoảng 6 amino acid mỗi giây ở tế bào chuột, 17 ở vi khuẩn lớn nhanh |
| một mRNA | vài ribosome nối đuôi nhau, mỗi chiếc có chuỗi riêng |
| một tế bào | từ 8 000 đến 72 000 ribosome trong một *E. coli*, tuỳ nó được ăn tốt đến đâu [@bremer1996] |
| một cơ thể | vài nghìn triệu triệu chuỗi haemoglobin mỗi giây |

Một vi khuẩn đói làm ít ribosome hơn, nhưng mỗi chiếc vẫn chạy gần nhanh như trước.

::: estimate est:g2-08-chains-in-a-second (Mỗi giây bạn làm xong bao nhiêu chuỗi haemoglobin?)
Cơ thể có khoảng $3.0 \times 10^{13}$ tế bào, và 84 phần trăm trong đó là hồng cầu [@sender2016]. Đó là $2.5 \times 10^{13}$ hồng cầu. Một hồng cầu sống khoảng 120 ngày, nên mỗi ngày $2.5 \times 10^{13}/120 = 2.1 \times 10^{11}$ chiếc được thay.

Một hồng cầu chứa khoảng 310 triệu phân tử haemoglobin, mỗi phân tử bốn chuỗi. Vậy là $1.24 \times 10^9$ chuỗi cho một tế bào. Một ngày có 86 400 giây, nên
$$ \frac{2.1 \times 10^{11} \times 1.24 \times 10^9}{86400} = 3.0 \times 10^{15} $$
chuỗi được làm xong trong một giây.

Nếu mỗi chuỗi mất 26 giây, khoảng $3.0 \times 10^{15} \times 26 = 7.8 \times 10^{16}$ ribosome đang làm haemoglobin trong cơ thể bạn khi bạn đọc dòng này.
:::

::: check chk:g2-08-longer-message
Một mRNA có 3 000 base là codon. Các ribosome của nó đứng cách nhau 100 base và đi 5,6 codon mỗi giây. Cứ bao lâu thì một chuỗi đã xong rời mRNA? Câu trả lời có phụ thuộc vào chiều dài của mRNA không?
:::
