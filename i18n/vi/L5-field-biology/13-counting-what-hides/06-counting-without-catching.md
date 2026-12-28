---
title: Đếm mà không bắt
source: content/L5-field-biology/13-counting-what-hides/06-counting-without-catching.md
source_hash: "0313ab95"
translator: agent:l5-ch13
reviewed_by: ""
---

Ngoài khơi bờ tây bắc nước Úc, một con cá dài bằng chiếc xe buýt bơi chậm rãi dưới mặt nước. Đó là cá nhám voi, *Rhincodon typus*, phủ đầy những đốm nhạt. Một người bơi chụp ảnh sườn trái của nó, phía sau các khe mang. Ba năm sau một người bơi khác chụp một tấm khác, và các đốm vẫn như thế.

Không ai sơn con cá này. Nó đã có dấu từ đầu.

## Những dấu mà thiên nhiên tạo ra

Một dấu tự nhiên phải làm được việc của một chấm sơn đỏ. Nó phải khác nhau từ con này sang con khác, phải ở lại, và phải đọc được. @fig:l5-13-natural-marks cho thấy ba loại.

- *Đốm.* Cá nhám voi ở rạn san hô Ningaloo được chụp ảnh từ năm 1992 đến 2004. Trong 581 tấm ảnh, một nhóm phân biệt được 159 con, và 60 con trong đó đã quay lại. Nhóm tính ra khoảng 300 đến 500 con cá nhám voi ở rạn này [@meekan2006].
- *Vằn.* Chúng khác nhau từ con hổ này sang con hổ khác, *Panthera tigris*. Các [[camera-trap|bẫy ảnh]] ở Ấn Độ chụp hổ ở bốn nơi. Chúng cho từ 4 đến 17 con hổ hơn một tuổi trong 100 kilômét vuông [@karanth1998].
- *Sẹo và vết khuyết.* Vây lưng của cá heo có thêm vết khuyết trong đời nó. Ở sông Mekong, những dấu như thế cho 85 con cá heo Irrawaddy, *Orcaella brevirostris*, với khoảng từ 78 đến 91 [@ryan2011].

::: figure fig:l5-13-natural-marks {fig=l5-13-natural-marks width=1 alt="Hình vẽ có ba cột và hai hàng. Hàng trên là ảnh thứ nhất và hàng dưới là ảnh thứ hai. Bên trái, các đốm nhạt của cá nhám voi, giống nhau ở cả hai hàng. Ở giữa, các vằn sẫm của hổ, khác nhau ở hai hàng. Bên phải, vây lưng của cá heo với hai vết khuyết; vây ở dưới có hai vết ấy và một vết thứ ba mới. Các chữ giữa hai hàng ghi giống nhau, khác nhau, và giống nhau, có thêm vết khuyết."}
Những dấu mà thiên nhiên tạo ra, mỗi dấu được thấy hai lần. Đây là hình vẽ, không phải ảnh chụp, và các hoa văn là tự đặt.
:::

Cách tính vẫn như cũ. Các con vật trong ảnh của đợt thứ nhất là $M$, của đợt thứ hai là $C$, và những con có trong cả hai là $R$.

Một điểm yếu mới bước vào. Con người hoặc chương trình phải quyết định hai tấm ảnh có cho thấy cùng một con vật không. *Họ bỏ sót một cặp trùng:* một con vật tính thành hai, $R$ quá nhỏ, và ước lượng quá cao. *Họ thấy một cặp trùng không có thật:* hai con vật tính thành một, $R$ quá lớn, và ước lượng quá thấp.

::: evidence ev:l5-13-snow-leopards (Mười sáu con báo tuyết và tám đôi mắt)
*Câu hỏi.* Con người phân biệt các con vật trong ảnh từ bẫy ảnh giỏi đến đâu?

*Phương pháp.* Một nhóm chụp ảnh 16 con báo tuyết, *Panthera uncia*, trong 40 lượt. Tám người, mỗi người làm riêng, xếp các tấm ảnh theo từng con [@johansson2020].

*Đối chứng.* Các con vật sống trong điều kiện nuôi nhốt, nên nhóm biết con nào ở trong mỗi tấm ảnh và có bao nhiêu con.

*Kết quả.* Tám người xếp sai 12,5 phần trăm số lượt. Các ước lượng ra quá cao, trung bình khoảng một phần ba.

*Loại trừ.* Rằng dấu tự nhiên được đọc mà không có lỗi.

*Còn bỏ ngỏ.* Lỗi này lớn bao nhiêu ngoài tự nhiên.
:::

Sẽ tốt hơn khi hai người ghép ảnh riêng rồi mới so với nhau, như bạn đã học với các tên gọi ở Chương 5.

::: field field:l5-13-same-pigeon (Ai quay lại quảng trường của bạn?) {hazard=1 minutes=30 season=any replicates=2 people=none}
*Câu hỏi.* Bạn có nhận ra được từng con vật nhờ những dấu có từ khi nó sinh ra không?

*Cách làm.* Chọn những con vật có hoa văn khác nhau: chim bồ câu trong ngõ phố, vịt hay bò bên ruộng lúa, mèo ở thị trấn nhiều vườn. Quan sát mười phút từ một chỗ công cộng. Vẽ đường viền của mỗi con và điền hoa văn của nó vào. Hôm sau quay lại đúng giờ ấy. Hãy vẽ trước khi nhìn trang thứ nhất.

*Đếm.* $M$ là số con vật trên trang thứ nhất, $C$ trên trang thứ hai, và $R$ trên cả hai. Đặt dấu cộng sau một cặp trùng mà bạn chắc và dấu hỏi sau một cặp còn ngờ. Tính ước lượng khi có và khi không có những cặp còn ngờ.

*Đối chứng.* Để người thứ hai ghép hai trang mà không thấy kết quả của bạn. Nếu các con vật trông giống hệt nhau, thì "tôi không phân biệt được chúng" là kết quả.

::: safety
Đứng ở nơi không có xe cộ đi qua, và không đứng trên bờ đê có nước sâu bên cạnh. Không chạm vào hay cho con vật nào ăn, và tránh xa chó cùng những con chim trông ốm yếu. Không chạm vào phân hay lông chim. Mang nước và mũ, và dùng thuốc chống muỗi lúc chạng vạng. Vào nhà khi nghe tiếng sấm. Không chụp ảnh người hay nhà của họ.
:::

*Khi bạn rời đi.* Mang theo đồ đạc và rác của bạn, và để nơi ấy như ban đầu.
:::

## Khi bạn không phân biệt được con này với con kia

Con cóc nào cũng trông như con cóc nào. Nhưng ý nghĩ phía sau cái lọ vẫn giúp được: tìm xem *bạn phát hiện được tỉ lệ nào*, rồi hiệu chỉnh cho phần còn lại. Đây là ba cách.

**Đến nhiều lần.** Bạn đến nhiều cái ao trong vài đêm và chỉ ghi "nghe thấy cóc" hoặc "không nghe thấy". Một cái ao mà bạn nghe thấy cóc vào đêm này nhưng không nghe thấy vào đêm khác cho biết bạn bỏ sót chúng thường xuyên đến đâu. Một nhóm làm việc này ở 32 vùng đất ngập nước tại Maryland. Với cóc Mỹ, *Anaxyrus americanus*, họ ước lượng rằng 49 trên 100 vùng có nó. Con số ấy cao hơn 44 phần trăm so với tỉ lệ những nơi có người từng nghe thấy nó [@mackenzie2002].

**Khoảng cách đến một đường.** Bạn đi dọc một [[transect|tuyến lấy mẫu]] và ghi mỗi con vật cách đường bao xa. Gần đường bạn thấy gần hết, và càng xa thì thấy càng ít, như với các cọc. Mức giảm cho biết bạn bỏ sót tỉ lệ nào, nếu ở ngay trên đường bạn gần như không bỏ sót gì.

**Tiếng gọi nghe bằng tai.** Vượn hót lúc bình minh, và bạn nghe thấy chúng từ lâu trước khi nhìn thấy. Ở đông bắc Campuchia, người ta lắng nghe loài vượn má vàng Trung Bộ, *Nomascus annamensis*, tại 13 địa điểm, mỗi nơi ba chốt nghe. Trong 77 nhóm hót, 36 nhóm được nghe từ hơn một chốt, và điều này cho biết tiếng hót đi được bao xa. Kết quả là khoảng một nhóm trong ba kilômét vuông [@kidney2016].

Khoảng cách cần một đường mà con vật không tìm đến cũng không tránh đi, còn tiếng gọi cần những con vật có gọi. Mọi cách này đều đặt câu hỏi của cái lọ: *trong những thứ có ở đó, tôi tìm thấy tỉ lệ nào?*

::: check chk:l5-13-choose-a-way
Cách nào hợp nhất, và vì sao: (a) báo hoa mai đi dọc lối mòn trong rừng ban đêm, (b) ếch trong 40 cái ao làng, (c) chim lớn trên đồng cỏ trống?
:::

Cái lọ còn đi xa hơn được, xuống tận những thứ mà bạn cần kính hiển vi để thấy.
