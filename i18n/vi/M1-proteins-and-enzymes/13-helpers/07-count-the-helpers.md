---
title: Đếm các kẻ trợ giúp
source: content/M1-proteins-and-enzymes/13-helpers/07-count-the-helpers.md
source_hash: "b880e34b"
translator: agent:m1-ch13
reviewed_by: ""
---

Đến đây bạn đã gặp ba kẻ trợ giúp trong ba enzyme. Như thế có điển hình không? Mục này đếm.

## Một bảng có 4 616 hàng

UniProt là một thư viện công cộng về protein. Con người và các chương trình ghi vào đó những gì đã biết về từng protein. Một enzyme có phản ứng đã biết thì có một số EC. Chữ số đầu gọi tên loại phản ứng, từ 1 cho sự chuyển electron đến 7 cho sự vận chuyển qua một lớp màng. Ở đó cũng có một ô tên là cofactor.

Bộ dữ liệu `human-cofactors` chứa các hàng của mọi protein ở người có số EC và đã được một người kiểm tra: 4 616 protein, trong bản phát hành tháng 11 năm 2026 [@uniprothumancofactors2026]. Mỗi hàng có tên gene, số EC và các cofactor.

Bảng dưới đây là một mẫu nhỏ, cứ 200 hàng của tệp lấy một hàng. Nó đủ ngắn để làm việc bằng bút chì.

| Hàng | Gene | EC | Cofactor trong bảng |
| --- | --- | --- | --- |
| 200 | BTAF1 | 3.6.4 | |
| 400 | ENTPD3 | 3.6.1.5 | Ca, Mg |
| 600 | F2 | 3.4.21.5 | |
| 800 | PGA3 | 3.4.23.1 | |
| 1000 | NDUFV2 | 7.1.1.2 | sắt với lưu huỳnh |
| 1200 | WEE1 | 2.7.10.2 | Mg |
| 1400 | STT3A | 2.4.99.18 | Mg, Mn |
| 1600 | ARSF | 3.1.6.1 | Ca |
| 1800 | CYP27A1 | 1.14.15.15 | haem |
| 2000 | PRKG1 | 2.7.11.12 | |
| 2200 | GFOD2 | 1 | |
| 2400 | PLA2G4F | 3.1.1.4 | Ca |
| 2600 | USP53 | 3.4.19.12 | |
| 2800 | SPPL2C | 3.4.23 | |
| 3000 | CYB561A3 | 7.2.1.3 | haem |
| 3200 | NEU4 | 3.2.1.18 | |
| 3400 | RNF185 | 2.3.2.27 | |
| 3600 | SIRAL1 | 3.2.2.5 | |
| 3800 | RAB17 | 3.6.5.2 | Mg |
| 4000 | SSU72 | 3.1.3.16 | |
| 4200 | SMARCAL1 | 3.6.4 và 5.6.2 | |
| 4400 | ADAMTS5 | 3.4.24 | Zn |
| 4600 | AK5 | 2.7.4.3 và 2.7.4.6 | |

::: lab lab:m1-13-count-the-helpers (Bao nhiêu enzyme của người có một kẻ trợ giúp?) {kind=data data=human-cofactors minutes=45}
*Câu hỏi.* Bao nhiêu phần các enzyme của người có một cofactor trong bảng, và cofactor nào thường gặp nhất?

*Dự đoán của bạn.* Hãy xem lại câu trả lời thứ ba của bạn ở đầu chương. Hãy viết thêm kim loại mà bạn nghĩ sẽ đứng đầu.

*Các bước.*

1. Dùng bảng nhỏ. Đếm số hàng, và số hàng có một cofactor. Tính tỉ lệ.
2. Một mẫu 23 hàng có thể cách sự thật bao xa? Với một tỉ lệ $p$, sai số thường gặp là $\sqrt{p(1-p)/n}$. Với $p$ gần 0,4 và $n = 23$, nó vào khoảng 0,10. Hãy viết tỉ lệ của bạn cùng sai số này.
3. Bây giờ hãy lấy cả tệp. Đếm các hàng có ô cofactor trống bằng một bảng tính, hoặc bằng vài dòng chương trình, rồi tính lại tỉ lệ.
4. Đếm xem mỗi cofactor xuất hiện bao nhiêu lần. Một hàng có thể chứa vài cofactor, cách nhau bằng dấu chấm phẩy.
5. Xếp các hàng theo chữ số đầu của số EC và tìm tỉ lệ trong mỗi lớp.
6. Tìm các gene ADH1B, MDH2, CA2, CAT và PDHA1 rồi so sánh các hàng ấy với chương này.

*Từ các số đếm tới một câu trả lời.* Mẫu nhỏ cho 10 trên 23, tức 0,43. Cả tệp cho 1 676 trên 4 616, tức 0,36. Hai con số hợp với nhau trong phạm vi sai số của mẫu.

*Điều gì có thể sai.* Một ô trống nói rằng chưa ai ghi một cofactor vào đó. Nó không nói rằng không có cofactor nào. Và bảng ghi Mg và Mn cạnh nhau khi cả hai đều làm việc được trong ống nghiệm, dù trong tế bào kim loại nào làm công việc ấy.
:::

## Các số đếm nói gì

@fig:m1-13-cofactor-counts cho thấy kết quả của cả tệp. Magnesium đứng đầu, với 734 enzyme. Nhiều enzyme trong số này làm việc với ATP, chất mang một ion magnesium trên các nhóm phosphate của nó. Zinc đứng thứ hai với 333. Các coenzyme đứng xa phía sau các kim loại: 102 enzyme có một flavin, 52 có pyridoxal phosphat, và 13 có thiamine diphosphate.

::: figure fig:m1-13-cofactor-counts {fig=m1-13-cofactor-counts width=1 alt="Các thanh ngang cho số enzyme của người có mỗi cofactor. Magnesium 734, zinc 333, manganese 279, calcium 158, flavin 102, haem 91, sắt hai cộng 82, pyridoxal phosphat 52, thiamine diphosphate 13, biotin 5. Kim loại màu tối, phân tử hữu cơ màu nhạt, còn haem, một vòng hữu cơ có một kim loại, thì nửa này nửa kia."}
Số enzyme của người có một cofactor nhất định trong UniProt, trên 4 616 enzyme có số EC. Ion kim loại màu tối, phân tử hữu cơ màu nhạt, haem có cả hai màu. Một enzyme có thể nằm trong nhiều thanh [@uniprothumancofactors2026].
:::

Đếm không phải là xếp hạng tầm quan trọng. Mười ba enzyme có thiamine diphosphate là ít, vậy mà không ai sống được nếu thiếu chúng. Một chiếc ô tô có nhiều bu lông và một vô lăng.

Các lớp cũng khác nhau. Trong các enzyme chuyển electron (EC 1), 59 phần trăm có một cofactor trong bảng. Trong các enzyme cắt bằng nước (EC 3), con số là 38 phần trăm, và trong các enzyme chuyển nhóm (EC 2) là 25 phần trăm. Electron là thứ mà các mạch bên xử lí kém nhất (@sec:what-side-chains-lack).

## Kẻ trợ giúp mà bảng bỏ sót

Bạn đã làm bước 6 chưa? Alcohol dehydrogenase, ADH1B, có zinc trong hàng của nó. Malate dehydrogenase, MDH2, không có gì cả. Cả hai làm việc với $\mathrm{NAD^+}$ ở mỗi vòng. Bảng đã quên nó chăng?

Không. Những người làm UniProt ghi $\mathrm{NAD^+}$ vào *phản ứng*, như một cơ chất đi vào và đi ra với một dạng khác. Họ dành từ cofactor cho thứ ở nguyên tại chỗ. Không cách nhìn nào sai. Nếu bạn đếm mọi enzyme dùng $\mathrm{NAD^+}$, tỉ lệ của EC 1 sẽ cao hơn.

Vậy hãy mang ba câu hỏi đến với bất cứ phép đếm nào trong sinh học. Thế nào thì được tính là một? Ai đã điền bảng, và dựa vào đâu? Một ô trống nghĩa là gì? Bài tổng quan mà bạn đã gặp ở @sec:a-zinc-in-the-enzyme nói rằng gần một nửa tổng số enzyme cần một kim loại [@waldron2009]. Trong tệp của ta, 1 507 trên 4 616 hàng có ghi một kim loại, tức 33 phần trăm. Hai con số không khớp nhau, và chúng không cần phải khớp. Bài tổng quan nói về enzyme trong mọi sinh vật, còn tệp chỉ nói về những enzyme của người mà có ai đó đã ghi kim loại xuống.

::: check chk:m1-13-empty-field
Một chương trình thấy rằng 64 phần trăm các enzyme của người "làm việc không cần cofactor". Câu ấy nên nói thế nào?
:::

::: check chk:m1-13-larger-sample
Một mẫu phải lớn đến đâu để sai số thường gặp là 0,05 thay cho 0,10?
:::
