---
title: Một mô hình mà máy đọc được
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/05-a-model-that-a-machine-can-read.md
source_hash: "16dce2f6"
translator: agent:f5-ch16
reviewed_by: ""
---

Dây thần kinh mực của năm 1952 có một địa chỉ. Hãy gõ BIOMD0000000020 vào trang của BioModels, và nó hiện ra: bốn tốc độ thay đổi, mọi con số, và một tệp 30 kilobyte mà máy tính chạy được [@biomodels20]. Alan Hodgkin và Andrew Huxley đã in các phương trình ấy trên giấy, rất lâu trước khi có những tệp như thế [@hodgkin1952]. Bây giờ bạn không phải gõ gì. Chương 11, Xung thần kinh, sẽ đưa bạn đến đó để tự chạy dây thần kinh.

Làm sao một tệp viết cho chương trình này lại chạy được trong chương trình khác? Phải có một ngôn ngữ chung. Năm 2003, Michael Hucka và cộng sự công bố một ngôn ngữ không thuộc về chương trình nào [@hucka2003]. Nó tên là SBML, viết tắt của Systems Biology Markup Language. Khoảng 280 chương trình dùng được nó [@tiwari2021].

## Đọc một tệp

Đây là cây hướng dương trong ngôn ngữ ấy, rút gọn còn những dòng chính.

```text
<parameter id="h" value="8.92"   units="cm"      constant="false"/>
<parameter id="H" value="254.5"  units="cm"      constant="true"/>
<parameter id="r" value="0.0969" units="per_day" constant="true"/>

<rateRule variable="h">   r * h * (1 - h / H)   </rateRule>
```

Bạn đọc được tệp này mà không cần học khoá nào. Có ba đại lượng, mỗi đại lượng có một tên, một giá trị và một đơn vị. Chữ `constant` nói cái nào là biến trạng thái và cái nào là tham số: `h` được thay đổi, hai cái kia thì không. Dòng cuối nói tốc độ thay đổi của `h` là gì. @fig:f5-16-sheet-to-file cho thấy trong tệp không có gì mới. Nó là tờ giấy của bạn, từng dòng một.

::: figure fig:f5-16-sheet-to-file {fig=f5-16-sheet-to-file width=1 alt="Bên trái, một tờ giấy viết tay: lúc đầu, 8,92 xentimét, các tham số H và r có giá trị và đơn vị, và bên dưới là một ô bo tròn tên là h với một mũi tên liền đi vào, tên là lớn lên, và hai mũi tên đứt nét từ ô đến mũi tên ấy, một có dấu cộng và một có dấu trừ. Bên phải, một tệp có bốn phần, một phần cho h, một cho H, một cho r và một cho tốc độ của h. Những đường mảnh nối mỗi phần của tờ giấy với phần của nó trong tệp."}
Từ tờ giấy đến tệp. Mỗi phần bên phải có chỗ của nó ở bên trái. Điều gì tờ giấy không nói thì tệp cũng không nói được.
:::

Chúng tôi đã viết gọn dòng cuối. Trong tệp thật, mỗi dấu của phép tính là một từ riêng, vì những tệp như thế do chương trình viết và chương trình đọc. Cả tệp nằm trong bộ dữ liệu `sunflower-1919` của bộ sách này, trong thư mục `data/F5`.

Tệp ngăn được điều gì? Không ai phải gõ lại một con số, nên không dấu thập phân nào bị dời. Một giá trị bị thiếu lộ ra ngay, vì chương trình dừng lại ở đó. Và vì mỗi con số có đơn vị, một chương trình kiểm tra có thể phát hiện chỗ xentimét bị cộng với ngày.

Nó không ngăn được điều gì? Hãy nhớ 66 tệp mà các tác giả đã gửi đến BioModels: 29 tệp không cho ra ngay hình của bài báo [@tiwari2021]. Một con số sai trong một dạng đúng vẫn là sai. Và tệp không nói phải lấy bước nào, hình nào phải hiện ra, hay vì sao mũi tên nằm ở đó. Những điều ấy bạn vẫn phải viết trên một tờ giấy cho người đọc.

::: example ex:f5-16-units-by-machine (Một chương trình kiểm tra nhìn thấy gì)
Hãy tách dòng của tốc độ ra cùng với đơn vị. Ngoặc $1 - h/H$ có xentimét chia xentimét, nên không có đơn vị. Rồi $r \, h$ là "mỗi ngày" nhân xentimét, tức là xentimét mỗi ngày. Tốc độ thay đổi của $h$ phải có đúng đơn vị này, nên dòng ấy qua được. Bây giờ giả sử có người quên $H$ và viết $r\,h\,(1 - h)$. Trong ngoặc là 1 trừ vài xentimét, và chương trình kêu lên trước khi có gì chạy.
:::

## Một nơi cho các mô hình ở

Tác giả chuyển đi, ổ đĩa hỏng, và địa chỉ trên bài báo không dẫn đến đâu cả. Vậy một mô hình cần một nơi công cộng giữ nó.

::: definition def:f5-16-model-archive (Kho lưu trữ mô hình) {lean="none: this is a definition in words of a kind of public collection; there is no statement to prove"}
**Kho lưu trữ mô hình** là một bộ sưu tập công cộng giữ các mô hình dưới dạng tệp mà máy đọc được, cho mỗi mô hình một tên lâu bền và cho mỗi lần thay đổi một phiên bản mới.
:::

BioModels là một kho như thế. Nó bắt đầu năm 2005 [@malik2020], và với dây thần kinh mực bạn thấy được nó làm gì với một mô hình. Dây thần kinh đến kho ngày 13 tháng 9 năm 2005 dưới tên BIOMD0000000020. Ngày 21 tháng 8 năm 2024 nó có phiên bản thứ ba, và các phiên bản cũ vẫn còn đó để so [@biomodels20].

Năm 2019 bộ sưu tập có khoảng 2 000 mô hình lấy từ các bài báo. Với khoảng 800 mô hình trong số này, một người biên tập đã làm điều bạn làm với cây hướng dương: chạy mô hình và so nó với hình của bài báo [@malik2020]. Những mô hình ấy được gọi là *curated*, nghĩa là đã qua biên tập.

Bài báo kể một câu chuyện, còn người đọc muốn nhiều hơn một tệp: mô hình, dữ liệu, các thiết đặt của lần chạy, một tờ giấy để đọc. Chúng thuộc về nhau trong một gói. COMBINE archive là một gói như thế: một tệp zip có danh sách những thứ bên trong, các mô hình và ghi chú nếu có [@bergmann2014]. Từ "archive" ở đây có hai nghĩa: BioModels là một thư viện, còn một COMBINE archive là một cuốn sách có kèm phụ lục.

::: check chk:f5-16-find-the-state-variable
Một tệp có các dòng `S`, giá trị 95, constant false; `I`, giá trị 5, constant false; `b`, giá trị 0,8, constant true. Mô hình có bao nhiêu biến trạng thái? Bạn còn cần gì nữa để chạy nó?
:::

Gói đã đóng xong và có địa chỉ. Người lạ có được phép mở nó không?
